import torch
import torch.nn as nn
import urllib.request
import urllib.parse
from http.server import BaseHTTPRequestHandler, HTTPServer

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
model.load_state_dict(torch.load("venue_model_v3.pt"))
model.eval()
print("Loaded venue_model_v3.pt")

def complete(prompt, temperature=0.4, length=180):
    prompt = "".join(ch for ch in prompt if ch in stoi)
    context = encode(prompt)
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

TYPES = ["wedding hall", "conference venue", "birthday party venue",
         "corporate event space", "banquet hall", "community hall", "rooftop venue"]
CAPACITIES = ["fifty", "eighty", "one hundred", "one hundred and twenty",
              "one hundred and fifty", "two hundred", "two hundred and fifty",
              "three hundred", "four hundred", "five hundred"]
PRICES = ["twenty", "twenty-five", "thirty", "thirty-five", "forty",
          "forty-five", "fifty", "sixty", "seventy-five", "one hundred"]

def options_html(values, selected):
    html = ""
    for value in values:
        mark = " selected" if value == selected else ""
        html += f'<option value="{value}"{mark}>{value}</option>'
    return html

PAGE = """
<!DOCTYPE html>
<html>
<head><title>Bahar Venue Listing Generator</title></head>
<body style="font-family: Arial; max-width: 600px; margin: 40px auto; padding: 20px;">
<h1>Bahar Venue Listing Generator</h1>
<p>Enter your venue details. Our AI model will write your listing.</p>
<form method="POST">
  <p>Venue name:<br><input name="name" value="{name}" style="width:100%; padding:8px;"></p>
  <p>City:<br><input name="city" value="{city}" style="width:100%; padding:8px;"></p>
  <p>Venue type:<br><select name="type" style="width:100%; padding:8px;">{type_options}</select></p>
  <p>Capacity (guests):<br><select name="capacity" style="width:100%; padding:8px;">{capacity_options}</select></p>
  <p>Price (pounds per hour):<br><select name="price" style="width:100%; padding:8px;">{price_options}</select></p>
  <p><button type="submit" style="padding:10px 20px;">Generate listing</button></p>
</form>
{result}
</body>
</html>
"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_page("", "", TYPES[0], CAPACITIES[5], PRICES[4], "")

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8")
        fields = urllib.parse.parse_qs(body)
        name = fields.get("name", [""])[0].strip()
        city = fields.get("city", [""])[0].strip()
        venue_type = fields.get("type", [TYPES[0]])[0]
        capacity = fields.get("capacity", [CAPACITIES[5]])[0]
        price = fields.get("price", [PRICES[4]])[0]
        prompt = (f"Venue: {name} in {city}. A beautiful {venue_type} for up to "
                  f"{capacity} guests. Price from {price} pounds per hour. Features:")
        listing = complete(prompt)
        result = f'<div style="background:#f2f2f2; padding:15px; border-radius:8px;"><h2>Your listing</h2><p>{listing}</p></div>'
        self.send_page(name, city, venue_type, capacity, price, result)

    def send_page(self, name, city, venue_type, capacity, price, result):
        html = PAGE.format(
            name=name, city=city,
            type_options=options_html(TYPES, venue_type),
            capacity_options=options_html(CAPACITIES, capacity),
            price_options=options_html(PRICES, price),
            result=result,
        )
        self.send_response(200)
        self.send_header("Content-Type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

    def log_message(self, format, *args):
        pass

print("Open http://localhost:8001 in your browser")
print("Press Ctrl+C in this terminal to stop the server")
HTTPServer(("localhost", 8001), Handler).serve_forever()