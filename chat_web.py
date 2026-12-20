import torch
import torch.nn as nn
import torch.nn.functional as F

checkpoint = torch.load("bahar_chat_model.pt", map_location="cpu")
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

def decode(ids):
    return "".join(itos[i] for i in ids)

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

model = ChatModel()
model.load_state_dict(checkpoint["model_state"])
model.eval()

def ask_model(history):
    prompt = history[-block_size:]
    ids = encode(prompt)
    if not ids:
        ids = encode("User: Hello\nAssistant:")
    idx = torch.tensor([ids], dtype=torch.long)
    answer = ""

    with torch.no_grad():
        for _ in range(100):
            logits = model(idx[:, -block_size:])[:, -1, :] / 0.5
            probs = F.softmax(logits, dim=-1)
            next_id = torch.multinomial(probs, num_samples=1)
            next_char = itos[next_id.item()]
            answer += next_char
            idx = torch.cat((idx, next_id), dim=1)

            if "\n\n" in answer or "\nUser:" in answer:
                break

    answer = answer.split("\n\n")[0].split("\nUser:")[0].strip()
    return answer or "I do not know yet."

from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
import html

history = ""

page = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Bahar AI</title>
<style>
body { font-family: Arial, sans-serif; max-width: 760px; margin: 40px auto; padding: 20px; background: #f5f5f5; }
.box { background: white; padding: 24px; border-radius: 16px; }
input { width: 78%; padding: 12px; font-size: 16px; }
button { padding: 12px 18px; font-size: 16px; cursor: pointer; }
.answer { background: #eef4ff; padding: 14px; border-radius: 10px; margin-top: 18px; }
.small { color: #555; }
</style>
</head>
<body>
<div class="box">
<h1>Bahar AI</h1>
<p class="small">Your small general AI model, trained from scratch. It may make mistakes.</p>
<form method="post" action="/chat">
<input name="question" placeholder="Ask Bahar a question" autofocus>
<button type="submit">Ask</button>
</form>
__ANSWER__
</div>
</body>
</html>
"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_page("")

    def do_POST(self):
        global history
        length = int(self.headers.get("Content-Length", 0))
        data = self.rfile.read(length).decode("utf-8")
        question = parse_qs(data).get("question", [""])[0].strip()

        if question:
            history += f"User: {question}\nAssistant:"
            answer = ask_model(history)
            history += f" {answer}\n\n"
            history = history[-500:]
            result = f'<div class="answer"><b>You:</b> {html.escape(question)}<br><br><b>Bahar:</b> {html.escape(answer)}</div>'
        else:
            result = '<div class="answer">Please type a question.</div>'

        self.send_page(result)

    def send_page(self, answer):
        body = page.replace("__ANSWER__", answer).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        pass

print("Bahar AI web page is running.")
print("Open http://localhost:8002 in your browser.")
print("Leave this terminal running. Press Ctrl+C only when you finish.")
HTTPServer(("localhost", 8002), Handler).serve_forever()
