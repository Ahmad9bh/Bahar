import torch
import re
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
    vocab = checkpoint.get("pieces") or checkpoint["chars"]
    model = ChatModel(
        vocab_size=len(vocab),
        block_size=checkpoint["block_size"],
        n_embd=checkpoint["n_embd"],
        n_head=checkpoint["n_head"],
        n_layer=checkpoint["n_layer"],
    )
    model.load_state_dict(checkpoint["model_state"])
    model.eval()
    return model, (vocab, checkpoint.get("merges")), checkpoint["block_size"]

def encode_subword(text, pieces, merges):
    stoi = {piece: i for i, piece in enumerate(pieces)}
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
    ids=[]
    for part in re.findall(r"[A-Za-z]+|[0-9]+|\s|[^\sA-Za-z0-9]", text):
        if part.isspace():
            if part in stoi: ids.append(stoi[part])
        else:
            for piece in encode_word(part):
                if piece in stoi:
                    ids.append(stoi[piece])
                else:
                    for ch in piece.replace("</w>", ""):
                        if ch in stoi: ids.append(stoi[ch])
    return ids

def ask_greedy(model, vocab_info, block_size, question):
    vocab, merges = vocab_info
    itos = {i: piece for i, piece in enumerate(vocab)}
    prompt = f"User: {question}\nAssistant:"
    if merges:
        ids = encode_subword(prompt, vocab, merges)
    else:
        stoi = {ch: i for i, ch in enumerate(vocab)}
        ids = [stoi[ch] for ch in prompt if ch in stoi]
    idx = torch.tensor([ids], dtype=torch.long)
    answer = ""
    with torch.no_grad():
        for _ in range(60 if merges else 100):
            logits = model(idx[:, -block_size:])[:, -1, :]
            next_id = torch.argmax(logits, dim=-1, keepdim=True)
            piece = itos[next_id.item()]
            answer += piece.replace("</w>", "") if merges else piece
            idx = torch.cat((idx, next_id), dim=1)
            if "\n\n" in answer or "\nUser:" in answer:
                break
    answer = answer.split("\n\n")[0].split("\nUser:")[0].strip()
    return answer or "I do not know yet."

from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, quote
import html

checkpoint_path = "bahar_subword_v23_final.pt"
model, vocab_info, block_size = load_model(checkpoint_path)

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        question = parse_qs(self.path.split("?", 1)[1] if "?" in self.path else "").get("q", [""])[0]
        answer = ask_greedy(model, vocab_info, block_size, question) if question else ""
        page = f"""<!doctype html><html><head><title>Bahar subword v23 chat</title></head><body>
        <h1>Bahar subword v23 chat</h1>
        <p>Local page on your computer only. Bahar scored honest 10/10 main and 5/5 lowercase; fixed 10/10 main and 5/5 lowercase; unseen 0/10 and 0/5.</p>
        <form><input name="q" value="{html.escape(question, quote=True)}" size="60"><button>Ask</button></form>
        <p><b>You:</b> {html.escape(question)}</p>
        <p><b>Bahar:</b> {html.escape(answer)}</p>
        </body></html>"""
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(page.encode())

print("Open http://localhost:8023 in your browser.")
print("Leave this terminal alone. Press Ctrl+C only after you finish.")
HTTPServer(("localhost", 8023), Handler).serve_forever()
