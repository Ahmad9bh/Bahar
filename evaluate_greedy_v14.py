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

lowercase_tests = [
    ("what is your name?", "bahar"),
    ("what is the capital of france?", "paris"),
    ("how many days are in a week?", "seven"),
    ("what is two plus two?", "four"),
    ("are you human?", "not a human"),
]

new_tests = [
    ("What is the capital of Spain?", "madrid"),
    ("What is the capital of Italy?", "rome"),
    ("What is the capital of Canada?", "ottawa"),
    ("What is gravity?", "force"),
    ("What is the internet?", "network"),
    ("How can I improve my English?", "practise"),
    ("What does honest mean?", "truth"),
    ("What is a website?", "pages"),
    ("Why is water important?", "body"),
    ("What is two plus three?", "five"),
]

new_lowercase_tests = [
    ("what is the capital of spain?", "madrid"),
    ("what is python used for?", "websites"),
    ("who built you?", "ahmad"),
    ("how many hours are in a day?", "twenty four"),
    ("what is the largest ocean?", "pacific"),
]

def run_tests(model, chars, block_size, test_list):
    score = 0
    for number, (question, expected) in enumerate(test_list, start=1):
        answer = ask_greedy(model, chars, block_size, question)
        passed = expected in answer.lower()
        if passed:
            score += 1
        print(f"Test {number}: {question}")
        print("Bahar:", answer)
        print("Expected word:", expected)
        print("Result:", "PASS" if passed else "FAIL")
        print()
    return score

def test_model(path, label):
    model, chars, block_size = load_model(path)
    print()
    print("=" * 50)
    print(label)
    print("File:", path)
    print()
    print("Main honest test, greedy decoding")
    main_score = run_tests(model, chars, block_size, tests)
    print(f"{label} honest main score: {main_score} out of 10")
    print()
    print("Honest lowercase test, greedy decoding")
    lower_score = run_tests(model, chars, block_size, lowercase_tests)
    print(f"{label} honest lowercase score: {lower_score} out of 5")
    print()
    print("New-question test, greedy decoding")
    new_score = run_tests(model, chars, block_size, new_tests)
    print(f"{label} new main score: {new_score} out of 10")
    print()
    print("New lowercase test, greedy decoding")
    new_lower_score = run_tests(model, chars, block_size, new_lowercase_tests)
    print(f"{label} new lowercase score: {new_lower_score} out of 5")
    return main_score, lower_score, new_score, new_lower_score

print("Bahar v14 honest and new-question test")
print("Baseline: Bahar v12 final honest 10/10 main, 5/5 lowercase; new 6/10, 3/5.")

v12_main, v12_lower, v12_new, v12_new_lower = test_model("bahar_chat_model_v12_final.pt", "Bahar v12 FINAL baseline")
v14_best_main, v14_best_lower, v14_best_new, v14_best_new_lower = test_model("bahar_chat_model_v14_best.pt", "Bahar v14 BEST checkpoint")
v14_final_main, v14_final_lower, v14_final_new, v14_final_new_lower = test_model("bahar_chat_model_v14_final.pt", "Bahar v14 FINAL model")

print()
print("Summary")
print("Bahar v12 final: honest", v12_main, "/10,", v12_lower, "/5; new", v12_new, "/10,", v12_new_lower, "/5")
print("Bahar v14 best: honest", v14_best_main, "/10,", v14_best_lower, "/5; new", v14_best_new, "/10,", v14_best_new_lower, "/5")
print("Bahar v14 final: honest", v14_final_main, "/10,", v14_final_lower, "/5; new", v14_final_new, "/10,", v14_final_new_lower, "/5")
