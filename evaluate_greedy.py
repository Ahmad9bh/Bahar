import torch
import torch.nn as nn
import torch.nn.functional as F

class Head(nn.Module):
    def __init__(self, n_embd, block_size, head_size, dropout=0.0):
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
    def __init__(self, n_embd, block_size, n_head):
        super().__init__()
        head_size = n_embd // n_head
        self.heads = nn.ModuleList([
            Head(n_embd, block_size, head_size) for _ in range(n_head)
        ])
        self.proj = nn.Linear(n_embd, n_embd)
        self.dropout = nn.Dropout(0.0)

    def forward(self, x):
        out = torch.cat([head(x) for head in self.heads], dim=-1)
        return self.dropout(self.proj(out))

class FeedForward(nn.Module):
    def __init__(self, n_embd):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(n_embd, 4 * n_embd),
            nn.ReLU(),
            nn.Linear(4 * n_embd, n_embd),
            nn.Dropout(0.0),
        )

    def forward(self, x):
        return self.net(x)

class Block(nn.Module):
    def __init__(self, n_embd, block_size, n_head):
        super().__init__()
        self.sa = MultiHeadAttention(n_embd, block_size, n_head)
        self.ffwd = FeedForward(n_embd)
        self.ln1 = nn.LayerNorm(n_embd)
        self.ln2 = nn.LayerNorm(n_embd)

    def forward(self, x):
        x = x + self.sa(self.ln1(x))
        x = x + self.ffwd(self.ln2(x))
        return x

class ChatModel(nn.Module):
    def __init__(self, vocab_size, block_size, n_embd, n_head, n_layer):
        super().__init__()
        self.block_size = block_size
        self.token_embedding = nn.Embedding(vocab_size, n_embd)
        self.position_embedding = nn.Embedding(block_size, n_embd)
        self.blocks = nn.Sequential(*[
            Block(n_embd, block_size, n_head) for _ in range(n_layer)
        ])
        self.ln_f = nn.LayerNorm(n_embd)
        self.lm_head = nn.Linear(n_embd, vocab_size)

    def forward(self, idx):
        B, T = idx.shape
        x = self.token_embedding(idx) + self.position_embedding(torch.arange(T))
        x = self.blocks(x)
        x = self.ln_f(x)
        return self.lm_head(x)

def load_model(path):
    checkpoint = torch.load(path, map_location="cpu")
    chars = checkpoint["chars"]
    model = ChatModel(
        vocab_size=len(chars),
        block_size=checkpoint["block_size"],
        n_embd=checkpoint["n_embd"],
        n_head=checkpoint["n_head"],
        n_layer=checkpoint["n_layer"],
    )
    model.load_state_dict(checkpoint["model_state"])
    model.eval()
    return model, chars, checkpoint["block_size"]

def ask_greedy(model, chars, block_size, question):
    stoi = {ch: i for i, ch in enumerate(chars)}
    itos = {i: ch for ch, i in stoi.items()}
    prompt = f"User: {question}\nAssistant:"
    ids = [stoi[ch] for ch in prompt if ch in stoi]
    idx = torch.tensor([ids], dtype=torch.long)
    answer = ""

    with torch.no_grad():
        for _ in range(100):
            logits = model(idx[:, -block_size:])[:, -1, :]
            next_id = torch.argmax(logits, dim=-1, keepdim=True)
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

def test_model(path, label, old_score):
    model, chars, block_size = load_model(path)
    score = 0
    print()
    print("=" * 50)
    print(label)
    print("File:", path)
    print("Old temperature 0.5 score:", old_score, "out of 10")
    print()

    for number, (question, expected) in enumerate(tests, start=1):
        answer = ask_greedy(model, chars, block_size, question)
        passed = expected in answer.lower()
        if passed:
            score += 1
        print(f"Test {number}: {question}")
        print("Bahar:", answer)
        print("Expected word:", expected)
        print("Result:", "PASS" if passed else "FAIL")
        print()

    print(f"{label} greedy score: {score} out of 10 ({score * 10}%)")
    return score

print("Greedy decoding test")
print("Greedy means always choose the most likely next character.")
print("Old scores at temperature 0.5: Bahar v2 7/10, v5 best 0/10, v5 final 5/10")

v2_score = test_model("bahar_chat_model_v2.pt", "Bahar v2", 7)
v5_best_score = test_model("bahar_chat_model_v5_best.pt", "Bahar v5 BEST checkpoint", 0)
v5_final_score = test_model("bahar_chat_model_v5_final.pt", "Bahar v5 FINAL model", 5)

print()
print("Summary with greedy decoding")
print("Bahar v2:", v2_score, "out of 10")
print("Bahar v5 best:", v5_best_score, "out of 10")
print("Bahar v5 final:", v5_final_score, "out of 10")
