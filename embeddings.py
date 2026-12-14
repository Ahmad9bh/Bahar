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
x = data[:-1]
y = data[1:]

class NeuralBigram(nn.Module):
    def __init__(self):
        super().__init__()
        self.embedding = nn.Embedding(vocab_size, 8)
        self.linear = nn.Linear(8, vocab_size)

    def forward(self, idx):
        emb = self.embedding(idx)
        return self.linear(emb)

model = NeuralBigram()
optimizer = torch.optim.Adam(model.parameters(), lr=0.05)
loss_fn = nn.CrossEntropyLoss()

for step in range(2000):
    logits = model(x)
    loss = loss_fn(logits, y)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()
    if step % 400 == 0:
        print(f"step {step}: loss {loss.item():.3f}")

print(f"final loss {loss.item():.3f}")
print("embedding for 'a':", model.embedding.weight[stoi["a"]].detach().round(decimals=2).tolist())

current = torch.tensor([stoi["a"]])
generated = [stoi["a"]]
for _ in range(120):
    logits = model(current)
    probs = torch.softmax(logits, dim=-1)
    next_id = torch.multinomial(probs, num_samples=1)
    generated.append(next_id.item())
    current = next_id[0]

print("\nGenerated text:")
print(decode(generated))