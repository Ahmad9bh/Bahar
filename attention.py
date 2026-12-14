import torch
import torch.nn as nn

torch.manual_seed(42)

text = (
    "ahmad is learning ai. "
    "ahmad is building a model. "
    "the model learns from text. "
    "learning ai takes time and practice. "
) * 20

chars = sorted(set(text))
vocab_size = len(chars)
stoi = {ch: i for i, ch in enumerate(chars)}
itos = {i: ch for ch, i in stoi.items()}
encode = lambda s: [stoi[ch] for ch in s]
decode = lambda ids: "".join(itos[i] for i in ids)

data = torch.tensor(encode(text), dtype=torch.long)
block_size = 8
n_embd = 16

class AttentionModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.token_embedding = nn.Embedding(vocab_size, n_embd)
        self.position_embedding = nn.Embedding(block_size, n_embd)
        self.query = nn.Linear(n_embd, n_embd, bias=False)
        self.key = nn.Linear(n_embd, n_embd, bias=False)
        self.value = nn.Linear(n_embd, n_embd, bias=False)
        self.output = nn.Linear(n_embd, vocab_size)
        self.last_weights = None

    def forward(self, idx):
        B, T = idx.shape
        x = self.token_embedding(idx) + self.position_embedding(torch.arange(T))
        q = self.query(x)
        k = self.key(x)
        v = self.value(x)
        scores = q @ k.transpose(-2, -1) / (n_embd ** 0.5)
        mask = torch.tril(torch.ones(T, T)) == 0
        scores = scores.masked_fill(mask, float("-inf"))
        weights = torch.softmax(scores, dim=-1)
        self.last_weights = weights.detach()
        attended = weights @ v
        return self.output(attended)

model = AttentionModel()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
loss_fn = nn.CrossEntropyLoss()

def get_batch():
    ix = torch.randint(0, len(data) - block_size, (64,))
    x = torch.stack([data[i:i + block_size] for i in ix])
    y = torch.stack([data[i + 1:i + block_size + 1] for i in ix])
    return x, y

for step in range(3000):
    x, y = get_batch()
    logits = model(x)
    loss = loss_fn(logits.view(-1, vocab_size), y.view(-1))
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    if step % 500 == 0:
        print(f"step {step}: loss {loss.item():.3f}")

print(f"final loss {loss.item():.3f}")

# Show attention: which characters does the last position look at?
sample = "ahmad is"
idx = torch.tensor([encode(sample)])
model(idx)
weights = model.last_weights[0, -1]
print(f"\nAttention from last character of '{sample}':")
for ch, w in zip(sample, weights.tolist()):
    print(f"  '{ch}': {w:.2f}")

# Generate text
context = encode("ahmad is")
generated = list(context)
for _ in range(120):
    idx = torch.tensor([context[-block_size:]])
    logits = model(idx)
    probs = torch.softmax(logits[0, -1], dim=-1)
    next_id = torch.multinomial(probs, num_samples=1).item()
    generated.append(next_id)
    context.append(next_id)

print("\nGenerated text:")
print(decode(generated))