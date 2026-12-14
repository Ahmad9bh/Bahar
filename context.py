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

block_size = 4  # how many previous characters the model sees

# Build examples: 4 characters in, next character out
X, Y = [], []
for i in range(len(data) - block_size):
    X.append(data[i:i + block_size])
    Y.append(data[i + block_size])
X = torch.stack(X)
Y = torch.tensor(Y)

class ContextModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, 8)
        self.hidden = nn.Linear(block_size * 8, 64)
        self.output = nn.Linear(64, vocab_size)

    def forward(self, idx):
        emb = self.embedding(idx)          # (batch, 4, 8)
        emb = emb.view(emb.shape[0], -1)   # join into (batch, 32)
        h = torch.tanh(self.hidden(emb))
        return self.output(h)

model = ContextModel()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
loss_fn = nn.CrossEntropyLoss()

for step in range(3000):
    ix = torch.randint(0, len(X), (64,))
    logits = model(X[ix])
    loss = loss_fn(logits, Y[ix])
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    if step % 500 == 0:
        print(f"step {step}: loss {loss.item():.3f}")

print(f"final loss {loss.item():.3f}")

# Generate: always feed the last 4 characters
context = encode("ahma")
generated = list(context)
for _ in range(120):
    idx = torch.tensor([context[-block_size:]])
    logits = model(idx)
    probs = torch.softmax(logits, dim=-1)
    next_id = torch.multinomial(probs, num_samples=1).item()
    generated.append(next_id)
    context.append(next_id)

print("\nGenerated text:")
print(decode(generated))