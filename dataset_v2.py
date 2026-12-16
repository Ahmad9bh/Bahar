import torch
import torch.nn as nn
import urllib.request
import random
import os

torch.manual_seed(42)
random.seed(42)

url = "https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt"
shakespeare = urllib.request.urlopen(url).read().decode("utf-8")
chars = sorted(set(shakespeare))
vocab_size = len(chars)
stoi = {ch: i for i, ch in enumerate(chars)}
itos = {i: ch for ch, i in stoi.items()}
encode = lambda s: [stoi[ch] for ch in s]
decode = lambda ids: "".join(itos[i] for i in ids)

names = ["Rose Hall", "The Grand Suite", "City Lights Venue", "The Garden Room",
         "Crystal Palace Hall", "The Royal Court", "Sunset Terrace", "The Old Mill",
         "Harmony Hall", "The Crystal Room", "Golden Gate Venue", "The Palm Suite",
         "Willow Barn", "The Sky Lounge", "Riverside Hall", "The Velvet Room"]
cities = ["Manchester", "Leeds", "Bradford", "London", "Birmingham", "Liverpool",
          "Sheffield", "York", "Newcastle", "Nottingham"]
types = ["wedding hall", "conference venue", "birthday party venue",
         "corporate event space", "banquet hall", "community hall", "rooftop venue"]
features = ["free parking", "a dance floor", "a stage", "air conditioning",
            "a kitchen for catering", "garden access", "wheelchair access",
            "a sound system", "a bridal room", "an outdoor terrace",
            "free wifi", "a projector and screen"]
capacities = ["fifty", "eighty", "one hundred", "one hundred and twenty",
              "one hundred and fifty", "two hundred", "two hundred and fifty",
              "three hundred", "four hundred", "five hundred"]
prices = ["twenty", "twenty-five", "thirty", "thirty-five", "forty",
          "forty-five", "fifty", "sixty", "seventy-five", "one hundred"]
hours = ["nine in the morning until eleven at night",
         "ten in the morning until midnight",
         "eight in the morning until ten at night",
         "all day and evening"]
notes = ["Book early for weekends.", "A deposit is required to confirm your date.",
         "Outside catering is welcome.", "Tables and chairs are included.",
         "Viewings are available every Saturday."]

def make_listing():
    name = random.choice(names)
    city = random.choice(cities)
    venue_type = random.choice(types)
    capacity = random.choice(capacities)
    price = random.choice(prices)
    feature1, feature2 = random.sample(features, 2)
    opening = random.choice(hours)
    note = random.choice(notes)
    style = random.randint(1, 4)
    if style == 1:
        return (f"Venue: {name} in {city}. A beautiful {venue_type} for up to "
                f"{capacity} guests. Price from {price} pounds per hour. "
                f"Features: {feature1} and {feature2}. Open {opening}. {note}\n")
    if style == 2:
        return (f"Venue: {name}, {city}. Looking for a {venue_type}? "
                f"This space welcomes up to {capacity} guests and costs from "
                f"{price} pounds per hour. It offers {feature1} and {feature2}. {note}\n")
    if style == 3:
        return (f"Venue: {name} in {city} is a popular {venue_type}. "
                f"Capacity: {capacity} guests. Hire price: from {price} pounds per hour. "
                f"Facilities include {feature1} and {feature2}. Open {opening}.\n")
    return (f"Venue: {name}, {city}. Celebrate in style at this {venue_type}, "
            f"perfect for up to {capacity} guests. Prices start at {price} pounds "
            f"per hour, with {feature1} and {feature2} included. {note}\n")

listings = [make_listing() for _ in range(3000)]
text = "".join(listings)
print("characters in dataset:", len(text))
print("Example listings:")
print(listings[0])
print(listings[1])

with open("venue_data_v2.txt", "w") as f:
    f.write(text)
print("Saved venue_data_v2.txt")

data = torch.tensor(encode(text), dtype=torch.long)
split = int(0.9 * len(data))
train_data = data[:split]
val_data = data[split:]

block_size = 64
n_embd = 64
n_head = 4
n_layer = 3
batch_size = 32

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
model.load_state_dict(torch.load("bahar_model.pt"))
print("Loaded bahar_model.pt (Shakespeare model)")

optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
loss_fn = nn.CrossEntropyLoss()

def get_batch(source):
    ix = torch.randint(0, len(source) - block_size, (batch_size,))
    x = torch.stack([source[i:i + block_size] for i in ix])
    y = torch.stack([source[i + 1:i + block_size + 1] for i in ix])
    return x, y

@torch.no_grad()
def estimate_loss(source, batches=20):
    model.eval()
    losses = []
    for _ in range(batches):
        x, y = get_batch(source)
        logits = model(x)
        losses.append(loss_fn(logits.view(-1, vocab_size), y.view(-1)).item())
    model.train()
    return sum(losses) / len(losses)

print(f"Before fine-tuning: val loss {estimate_loss(val_data):.3f}")

for step in range(501):
    if step % 100 == 0:
        print(f"step {step}: val loss {estimate_loss(val_data):.3f}")
    x, y = get_batch(train_data)
    logits = model(x)
    loss = loss_fn(logits.view(-1, vocab_size), y.view(-1))
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

torch.save(model.state_dict(), "venue_model_v2.pt")
size_kb = os.path.getsize("venue_model_v2.pt") / 1024
print(f"\nSaved venue_model_v2.pt ({size_kb:.0f} KB)")

model.eval()
context = encode("Venue:")
generated = list(context)
for _ in range(400):
    idx = torch.tensor([context[-block_size:]])
    logits = model(idx)
    probs = torch.softmax(logits[0, -1] / 0.5, dim=-1)
    next_id = torch.multinomial(probs, num_samples=1).item()
    generated.append(next_id)
    context.append(next_id)

print("\nGenerated listings:")
print(decode(generated))