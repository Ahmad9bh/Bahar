import torch
import torch.nn as nn
import torch.nn.functional as F

checkpoint = torch.load("bahar_chat_model_v5_best.pt", map_location="cpu")
chars = checkpoint["chars"]
vocab_size = len(chars)
block_size = checkpoint["block_size"]
n_embd = checkpoint["n_embd"]
n_head = checkpoint["n_head"]
n_layer = checkpoint["n_layer"]
dropout = 0.0

stoi = {ch: i for i, ch in enumerate(chars)}
itos = {i: ch for ch, i in stoi.items()}

def encode(text):
    return [stoi[ch] for ch in text if ch in stoi]

class Head(nn.Module):
    def __init__(self, head_size):
        super().__init__()
        self.key = nn.Linear(n_embd, head_size, bias=False)
        self.query = nn.Linear(n_embd, head_size, bias=False)
        self.value = nn.Linear(n_embd, head_size, bias=False)
        self.register_buffer("tril", torch.tril(torch.ones(block_size, block_size)))
        self.dropout = nn.Dropout(dropout)

    def forward(self, x):
        B, T, C = x.shape
        k = self.key(x)
        q = self.query(x)
        wei = q @ k.transpose(-2, -1) * (k.shape[-1] ** -0.5)
        wei = wei.masked_fill(self.tril[:T, :T] == 0, float("-inf"))
        wei = F.softmax(wei, dim=-1)
        wei = self.dropout(wei)
        v = self.value(x)
        return wei @ v

class MultiHeadAttention(nn.Module):
    def __init__(self):
        super().__init__()
        head_size = n_embd // n_head
        self.heads = nn.ModuleList([Head(head_size) for _ in range(n_head)])
        self.proj = nn.Linear(n_embd, n_embd)
        self.dropout = nn.Dropout(dropout)

    def forward(self, x):
        out = torch.cat([head(x) for head in self.heads], dim=-1)
        return self.dropout(self.proj(out))

class FeedForward(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(n_embd, 4 * n_embd),
            nn.ReLU(),
            nn.Linear(4 * n_embd, n_embd),
            nn.Dropout(dropout),
        )

    def forward(self, x):
        return self.net(x)

class Block(nn.Module):
    def __init__(self):
        super().__init__()
        self.sa = MultiHeadAttention()
        self.ffwd = FeedForward()
        self.ln1 = nn.LayerNorm(n_embd)
        self.ln2 = nn.LayerNorm(n_embd)

    def forward(self, x):
        x = x + self.sa(self.ln1(x))
        x = x + self.ffwd(self.ln2(x))
        return x

class ChatModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.token_embedding = nn.Embedding(vocab_size, n_embd)
        self.position_embedding = nn.Embedding(block_size, n_embd)
        self.blocks = nn.Sequential(*[Block() for _ in range(n_layer)])
        self.ln_f = nn.LayerNorm(n_embd)
        self.lm_head = nn.Linear(n_embd, vocab_size)

    def forward(self, idx):
        B, T = idx.shape
        x = self.token_embedding(idx) + self.position_embedding(torch.arange(T))
        x = self.blocks(x)
        x = self.ln_f(x)
        return self.lm_head(x)


def ask_model(model, question):
    prompt = f"User: {question}\nAssistant:"
    idx = torch.tensor([encode(prompt)], dtype=torch.long)
    answer = ""

    with torch.no_grad():
        for _ in range(100):
            logits = model(idx[:, -block_size:])[:, -1, :] / 0.5
            probs = F.softmax(logits, dim=-1)
            next_id = torch.multinomial(probs, num_samples=1)
            answer += itos[next_id.item()]
            idx = torch.cat((idx, next_id), dim=1)
            if "\n\n" in answer or "\nUser:" in answer:
                break

    answer = answer.split("\n\n")[0].split("\nUser:")[0].strip()
    return answer or "I do not know yet."

tests = [
    ("What is your name?", "bahar"),
    ("Who made you?", "ahmad"),
    ("What is the capital of France?", "paris"),
    ("What is the capital of Japan?", "tokyo"),
    ("What is the capital of Egypt?", "cairo"),
    ("Which planet is closest to the Sun?", "mercury"),
    ("How many days are in a week?", "seven"),
    ("What is two plus two?", "four"),
    ("What is Python?", "programming"),
    ("Are you human?", "not a human"),
]

def test_model(path, label):
    checkpoint = torch.load(path, map_location="cpu")
    model = ChatModel()
    model.load_state_dict(checkpoint["model_state"])
    model.eval()

    torch.manual_seed(42)
    score = 0
    print()
    print("=" * 50)
    print(label)
    print("File:", path)
    print()

    for number, (question, expected) in enumerate(tests, start=1):
        answer = ask_model(model, question)
        passed = expected in answer.lower()
        if passed:
            score += 1
        print(f"Test {number}: {question}")
        print("Bahar:", answer)
        print("Expected word:", expected)
        print("Result:", "PASS" if passed else "FAIL")
        print()

    print(f"{label} final score: {score} out of 10 ({score * 10}%)")
    return score

print("Bahar v5 honest test: best vs final")
print("Bahar v2 baseline: 7 out of 10 (70%)")

best_score = test_model("bahar_chat_model_v5_best.pt", "Bahar v5 BEST checkpoint")
final_score = test_model("bahar_chat_model_v5_final.pt", "Bahar v5 FINAL model")

print()
print("Summary")
print("Bahar v2:", "7 out of 10")
print("Bahar v5 best:", best_score, "out of 10")
print("Bahar v5 final:", final_score, "out of 10")
