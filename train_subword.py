import torch
import torch.nn as nn
import torch.nn.functional as F

torch.manual_seed(42)

with open("chat_data_v16.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Learn subword merges from dataset words.
from collections import Counter
import re
word_tokens = re.findall(r"[A-Za-z]+|[0-9]+|[^\sA-Za-z0-9]", text)
words = Counter(word_tokens)
vocab_words = {tuple(list(word) + ["</w>"]): count for word, count in words.items()}
merges = []
for step in range(300):
    pairs = Counter()
    for symbols, count in vocab_words.items():
        for first, second in zip(symbols, symbols[1:]):
            pairs[(first, second)] += count
    if not pairs:
        break
    best = pairs.most_common(1)[0][0]
    merges.append(best)
    new_vocab = {}
    for symbols, count in vocab_words.items():
        merged=[]; i=0
        while i < len(symbols):
            if i < len(symbols)-1 and (symbols[i], symbols[i+1]) == best:
                merged.append(symbols[i]+symbols[i+1]); i+=2
            else:
                merged.append(symbols[i]); i+=1
        new_vocab[tuple(merged)] = count
    vocab_words = new_vocab

pieces = sorted({piece for symbols in vocab_words for piece in symbols} | {" ", "\n"})
# Add every character as a fallback piece for new words.
pieces = sorted(set(pieces) | set(text))
vocab_size = len(pieces)
stoi = {piece: i for i, piece in enumerate(pieces)}
itos = {i: piece for piece, i in stoi.items()}

def encode_word(word):
    symbols = list(word) + ["</w>"]
    for first, second in merges:
        merged=[]; i=0
        while i < len(symbols):
            if i < len(symbols)-1 and symbols[i] == first and symbols[i+1] == second:
                merged.append(first+second); i+=2
            else:
                merged.append(symbols[i]); i+=1
        symbols = merged
    return symbols

def encode(s):
    ids=[]
    parts = re.findall(r"[A-Za-z]+|[0-9]+|\s|[^\sA-Za-z0-9]", s)
    for part in parts:
        if part.isspace():
            ids.append(stoi[part])
        else:
            for piece in encode_word(part):
                if piece in stoi:
                    ids.append(stoi[piece])
                else:
                    for ch in piece.replace("</w>", ""):
                        if ch in stoi:
                            ids.append(stoi[ch])
    return ids

def decode(ids):
    return "".join(itos[i].replace("</w>", "") for i in ids)

data = torch.tensor(encode(text), dtype=torch.long)
split = int(0.9 * len(data))
train_data = data[:split]
val_data = data[split:]

block_size = 64
batch_size = 32
n_embd = 128
n_head = 4
n_layer = 4
dropout = 0.1
max_steps = 3000
learning_rate = 0.001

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

    def forward(self, idx, targets=None):
        B, T = idx.shape
        x = self.token_embedding(idx) + self.position_embedding(torch.arange(T))
        x = self.blocks(x)
        x = self.ln_f(x)
        logits = self.lm_head(x)
        loss = None
        if targets is not None:
            loss = F.cross_entropy(logits.view(B * T, vocab_size), targets.view(B * T))
        return logits, loss

    def generate(self, idx, max_new_tokens=100, temperature=0.5):
        for _ in range(max_new_tokens):
            idx_cond = idx[:, -block_size:]
            logits, _ = self(idx_cond)
            logits = logits[:, -1, :] / temperature
            probs = F.softmax(logits, dim=-1)
            next_id = torch.multinomial(probs, num_samples=1)
            idx = torch.cat((idx, next_id), dim=1)
        return idx

def get_batch(split_name):
    source = train_data if split_name == "train" else val_data
    ix = torch.randint(len(source) - block_size, (batch_size,))
    x = torch.stack([source[i:i + block_size] for i in ix])
    y = torch.stack([source[i + 1:i + block_size + 1] for i in ix])
    return x, y

model = ChatModel()
optimizer = torch.optim.AdamW(model.parameters(), lr=learning_rate)

def estimate_loss(split_name, batches=20):
    model.eval()
    losses = []
    with torch.no_grad():
        for _ in range(batches):
            xb, yb = get_batch(split_name)
            _, loss = model(xb, yb)
            losses.append(loss.item())
    model.train()
    return sum(losses) / len(losses)

def save_checkpoint(path):
    torch.save({
        "model_state": model.state_dict(),
        "pieces": pieces,
        "merges": merges,
        "block_size": block_size,
        "n_embd": n_embd,
        "n_head": n_head,
        "n_layer": n_layer,
    }, path)

print("Dataset characters:", len(text))
print("Subword tokens:", len(data))
print("Learned merges:", len(merges))
print("Vocabulary size:", vocab_size)
print("Parameters:", sum(p.numel() for p in model.parameters()))
print("Training small subword Bahar on dataset v16 started. This may take several minutes.")
print("We will save the best checkpoint when val loss is lowest.")
print("Please wait. Do not press keys.")

best_val_loss = float("inf")
best_step = 0

for step in range(max_steps + 1):
    if step % 250 == 0:
        train_loss = estimate_loss("train")
        val_loss = estimate_loss("val")
        message = f"Step {step}: train loss {train_loss:.3f}, val loss {val_loss:.3f}"
        if val_loss < best_val_loss and step > 0:
            best_val_loss = val_loss
            best_step = step
            save_checkpoint("bahar_subword_model_best.pt")
            message += "  <- best so far, saved"
        print(message)

    if step == max_steps:
        break

    xb, yb = get_batch("train")
    _, loss = model(xb, yb)
    optimizer.zero_grad(set_to_none=True)
    loss.backward()
    optimizer.step()

save_checkpoint("bahar_subword_model_final.pt")
print("Saved final model: bahar_subword_model_final.pt")
print(f"Best checkpoint: step {best_step}, val loss {best_val_loss:.3f}")
print("Saved best model: bahar_subword_model_best.pt")

# Load the final model for samples. We will test best and final separately.
checkpoint = torch.load("bahar_subword_model_final.pt", map_location="cpu")
model.load_state_dict(checkpoint["model_state"])
model.eval()
for question in [
    "What is the capital of France?",
    "What is the capital of Spain?",
    "What is two plus three?",
    "How many days are in a week?",
    "Are you human?",
]:
    prompt = f"User: {question}\nAssistant:"
    start = torch.tensor([encode(prompt)], dtype=torch.long)
    output = model.generate(start, max_new_tokens=40, temperature=0.5)
    print("\nSample:")
    print(decode(output[0].tolist()))
