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

import html
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

model, chars, block_size = load_model("bahar_chat_model_v14_final.pt")
last_question = ""
last_answer = ""

def page():
    answer_box = ""
    if last_question:
        answer_box = f"""
        <div class="answer">
          <p><strong>You:</strong> {html.escape(last_question)}</p>
          <p><strong>Bahar:</strong> {html.escape(last_answer)}</p>
        </div>
        """
    return f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>Bahar AI</title>
  <style>
    body {{ font-family: Arial, sans-serif; max-width: 720px; margin: 40px auto; padding: 20px; }}
    input {{ width: 75%; padding: 12px; font-size: 16px; }}
    button {{ padding: 12px 18px; font-size: 16px; }}
    .answer {{ background: #f2f2f2; padding: 16px; margin-top: 20px; border-radius: 8px; }}
  </style>
</head>
<body>
  <h1>Bahar AI</h1>
  <p>Your small general AI model, trained from scratch. Bahar v14 final scored 10 out of 10 main and 5 out of 5 lowercase with greedy decoding. It may still make mistakes.</p>
  <form method="POST" action="/chat">
    <input name="question" placeholder="Ask Bahar a question" autofocus>
    <button type="submit">Ask</button>
  </form>
  {answer_box}
</body>
</html>"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(page().encode("utf-8"))

    def do_POST(self):
        global last_question, last_answer
        length = int(self.headers.get("Content-Length", 0))
        data = self.rfile.read(length).decode("utf-8")
        values = parse_qs(data)
        last_question = values.get("question", [""])[0].strip()
        if last_question:
            last_answer = ask_greedy(model, chars, block_size, last_question)
        else:
            last_answer = "Please ask a question."
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(page().encode("utf-8"))

    def log_message(self, format, *args):
        pass

print("Bahar AI web page is running.")
print("Open http://localhost:8008 in your browser.")
print("Leave this terminal running. Press Ctrl+C only when finished.")
HTTPServer(("localhost", 8008), Handler).serve_forever()
