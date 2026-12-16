import torch
import torch.nn as nn
import urllib.request

torch.manual_seed(42)

url = "https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt"
shakespeare = urllib.request.urlopen(url).read().decode("utf-8")
chars = sorted(set(shakespeare))
vocab_size = len(chars)
stoi = {ch: i for i, ch in enumerate(chars)}
itos = {i: ch for ch, i in stoi.items()}
encode = lambda s: [stoi[ch] for ch in s]
decode = lambda ids: "".join(itos[i] for i in ids)

block_size = 64
n_embd = 64
n_head = 4
n_layer = 3

class Head(nn.Module):
    def __init__(self, head_size):
        super().__init__()
        self.query = nn.Linear(n_embd, head_size, bias=False)
        self.key = nn.Linear(n_embd, head_size, bias=False)
        self.value = nn.Linear(n_embd, head_size, bias=False)

    def forward(self, x):
        B, T, C = x.shape
        q = self.query(x)
        k = self.key(x)
        v = self.value(x)
        scores = q @ k.transpose(-2, -1) / (k.shape[-1] ** 0.5)
        mask = torch.tril(torch.ones(T, T)) == 0
        scores = scores.masked_fill(mask, float("-inf"))
        weights = torch.softmax(scores, dim=-1)
        return weights @ v

class Block(nn.Module):
    def __init__(self):
        super().__init__()
        head_size = n_embd // n_head
        self.heads = nn.ModuleList([Head(head_size) for _ in range(n_head)])
        self.proj = nn.Linear(n_embd, n_embd)
        self.ffn = nn.Sequential(
            nn.Linear(n_embd, 4 * n_embd),
            nn.ReLU(),
            nn.Linear(4 * n_embd, n_embd),
        )
        self.ln1 = nn.LayerNorm(n_embd)
        self.ln2 = nn.LayerNorm(n_embd)

    def forward(self, x):
        attention = torch.cat([h(self.ln1(x)) for h in self.heads], dim=-1)
        x = x + self.proj(attention)
        x = x + self.ffn(self.ln2(x))
        return x

class Transformer(nn.Module):
    def __init__(self):
        super().__init__()
        self.token_embedding = nn.Embedding(vocab_size, n_embd)
        self.position_embedding = nn.Embedding(block_size, n_embd)
        self.blocks = nn.Sequential(*[Block() for _ in range(n_layer)])
        self.ln = nn.LayerNorm(n_embd)
        self.output = nn.Linear(n_embd, vocab_size)

    def forward(self, idx):
        B, T = idx.shape
        x = self.token_embedding(idx) + self.position_embedding(torch.arange(T))
        x = self.blocks(x)
        return self.output(self.ln(x))

model = Transformer()
model.load_state_dict(torch.load("venue_model_v2.pt"))
model.eval()
print("Loaded venue_model_v2.pt\n")

def generate_one(temperature=0.5, length=260):
    context = encode("Venue:")
    generated = list(context)
    for _ in range(length):
        idx = torch.tensor([context[-block_size:]])
        logits = model(idx)
        probs = torch.softmax(logits[0, -1] / temperature, dim=-1)
        next_id = torch.multinomial(probs, num_samples=1).item()
        if itos[next_id] == "\n":
            break
        generated.append(next_id)
        context.append(next_id)
    return decode(generated)

cities = ["Manchester", "Leeds", "Bradford", "London", "Birmingham", "Liverpool",
          "Sheffield", "York", "Newcastle", "Nottingham"]
features = ["parking", "dance floor", "stage", "air conditioning", "kitchen",
            "garden", "wheelchair", "sound system", "bridal room", "terrace",
            "wifi", "projector"]

def check(listing):
    has_city = any(city in listing for city in cities)
    has_capacity = "guests" in listing
    has_price = "pounds per hour" in listing
    has_feature = any(feature in listing for feature in features)
    return has_city, has_capacity, has_price, has_feature

passed = 0
totals = [0, 0, 0, 0]
for i in range(20):
    listing = generate_one()
    results = check(listing)
    for j, ok in enumerate(results):
        totals[j] += ok
    if all(results):
        passed += 1
        mark = "PASS"
    else:
        mark = "FAIL"
    print(f"{i + 1}. [{mark}] {listing}\n")

print("=== Quality score ===")
print(f"Passed all 4 checks: {passed} of 20 ({passed * 5}%)")
print(f"Has city: {totals[0]}/20")
print(f"Has capacity: {totals[1]}/20")
print(f"Has price: {totals[2]}/20")
print(f"Has feature: {totals[3]}/20")