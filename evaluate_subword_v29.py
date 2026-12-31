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

tests = [
    ("What is your name?", ["my name is bahar"]),
    ("Who made you?", ["ahmad built", "ahmad made", "made by ahmad"]),
    ("What is the capital of France?", ["capital of france is paris"]),
    ("What is the capital of Japan?", ["capital of japan is tokyo"]),
    ("What is the capital of Egypt?", ["capital of egypt is cairo"]),
    ("Which planet is closest to the Sun?", ["mercury is the closest planet", "mercury is the nearest planet", "mercury is the smallest planet and the closest"]),
    ("How many days are in a week?", ["seven days in a week"]),
    ("What is two plus two?", ["two plus two equals four"]),
    ("What is Python?", ["python is a programming language"]),
    ("Are you human?", ["i am not a human", "not a human"]),
]

lowercase_tests = [
    ("what is your name?", ["my name is bahar"]),
    ("what is the capital of france?", ["capital of france is paris"]),
    ("how many days are in a week?", ["seven days in a week"]),
    ("what is two plus two?", ["two plus two equals four"]),
    ("are you human?", ["i am not a human", "not a human"]),
]

fixed_tests = [
    ("What is the capital of Spain?", ["capital of spain is madrid"]),
    ("What is the capital of Italy?", ["capital of italy is rome"]),
    ("What is the capital of Canada?", ["capital of canada is ottawa"]),
    ("What is gravity?", ["gravity is a force"]),
    ("What is the internet?", ["internet is a network"]),
    ("How can I improve my English?", ["practise a little every day", "practice a little every day"]),
    ("What does honest mean?", ["honest means telling the truth"]),
    ("What is a website?", ["website is a set of pages"]),
    ("Why is water important?", ["body needs it to live", "body needs water"]),
    ("What is two plus three?", ["two plus three equals five"]),
]

fixed_lowercase_tests = [
    ("what is the capital of spain?", ["capital of spain is madrid"]),
    ("what is python used for?", ["python can build websites", "people use it for websites", "python is used for websites"]),
    ("who built you?", ["ahmad built"]),
    ("how many hours are in a day?", ["twenty four hours in a day", "twenty-four hours in a day", "24 hours in a day"]),
    ("what is the largest ocean?", ["pacific ocean is the largest ocean"]),
]

unseen_tests = [
    ("What colour do you get when you mix blue and yellow?", ["blue and yellow make green", "blue and yellow makes green", "mixing blue and yellow makes green", "you get green"]),
    ("What does a thermometer measure?", ["thermometer measures temperature", "measures temperature"]),
    ("Which season comes after winter?", ["spring comes after winter", "season after winter is spring"]),
    ("What is the opposite of hot?", ["opposite of hot is cold"]),
    ("How many minutes are in two hours?", ["one hundred twenty minutes", "one hundred and twenty minutes", "120 minutes"]),
    ("What do caterpillars turn into?", ["turn into butterflies", "become butterflies"]),
    ("How many sides does a hexagon have?", ["hexagon has six sides", "six sides"]),
    ("What gas do plants absorb from the air?", ["plants absorb carbon dioxide", "absorb carbon dioxide"]),
    ("What is the main ingredient in guacamole?", ["main ingredient in guacamole is avocado", "guacamole is made from avocado"]),
    ("How many continents are there?", ["seven continents", "there are seven continents"]),
]

unseen_lowercase_tests = [
    ("what do frogs start as?", ["frogs start as tadpoles", "start as tadpoles"]),
    ("which bird cannot fly but swims?", ["penguin cannot fly", "penguins cannot fly", "a penguin"]),
    ("how many wheels does a bicycle have?", ["bicycle has two wheels", "two wheels"]),
    ("what do you call frozen water?", ["frozen water is ice", "frozen water is called ice"]),
    ("which month comes after january?", ["february comes after january", "month after january is february"]),
]

def run_tests(model, chars, block_size, test_list):
    score = 0
    for number, (question, accepted) in enumerate(test_list, start=1):
        answer = ask_greedy(model, chars, block_size, question)
        passed = any(phrase in answer.lower() for phrase in accepted)
        if passed:
            score += 1
        print(f"Test {number}: {question}")
        print("Bahar:", answer)
        print("Accepted phrase:", " OR ".join(accepted))
        print("Result:", "PASS" if passed else "FAIL")
        print()
    return score

def test_model(path, label):
    model, chars, block_size = load_model(path)
    print()
    print("=" * 50)
    print(label)
    print("File:", path)
    print()
    print("Main honest test, greedy decoding")
    main_score = run_tests(model, chars, block_size, tests)
    print(f"{label} honest main score: {main_score} out of 10")
    print()
    print("Honest lowercase test, greedy decoding")
    lower_score = run_tests(model, chars, block_size, lowercase_tests)
    print(f"{label} honest lowercase score: {lower_score} out of 5")
    print()
    print("Fixed/seen question test, greedy decoding")
    fixed_score = run_tests(model, chars, block_size, fixed_tests)
    print(f"{label} fixed main score: {fixed_score} out of 10")
    print()
    print("Fixed/seen lowercase test, greedy decoding")
    fixed_lower_score = run_tests(model, chars, block_size, fixed_lowercase_tests)
    print(f"{label} fixed lowercase score: {fixed_lower_score} out of 5")
    print()
    print("Fresh unseen test, greedy decoding")
    unseen_score = run_tests(model, chars, block_size, unseen_tests)
    print(f"{label} unseen main score: {unseen_score} out of 10")
    print()
    print("Fresh unseen lowercase test, greedy decoding")
    unseen_lower_score = run_tests(model, chars, block_size, unseen_lowercase_tests)
    print(f"{label} unseen lowercase score: {unseen_lower_score} out of 5")
    return main_score, lower_score, fixed_score, fixed_lower_score, unseen_score, unseen_lower_score

print("Subword Bahar v29 honest, fixed and fresh unseen test")
print("Baseline subword Bahar v27 final is rescored here with accepted phrases. Fixed questions were once called new but are now in training data.")

v14_main, v14_lower, v14_fixed, v14_fixed_lower, v14_unseen, v14_unseen_lower = test_model("bahar_subword_v27_final.pt", "Subword Bahar v27 FINAL baseline")
v17_best_main, v17_best_lower, v17_best_fixed, v17_best_fixed_lower, v17_best_unseen, v17_best_unseen_lower = test_model("bahar_subword_v29_best.pt", "Subword Bahar v29 BEST checkpoint")
v17_final_main, v17_final_lower, v17_final_fixed, v17_final_fixed_lower, v17_final_unseen, v17_final_unseen_lower = test_model("bahar_subword_v29_final.pt", "Subword Bahar v29 FINAL model")

print()
print("Summary")
print("Subword Bahar v27 final: honest", v14_main, "/10,", v14_lower, "/5; fixed", v14_fixed, "/10,", v14_fixed_lower, "/5; unseen", v14_unseen, "/10,", v14_unseen_lower, "/5")
print("Subword Bahar v29 best: honest", v17_best_main, "/10,", v17_best_lower, "/5; fixed", v17_best_fixed, "/10,", v17_best_fixed_lower, "/5; unseen", v17_best_unseen, "/10,", v17_best_unseen_lower, "/5")
print("Subword Bahar v29 final: honest", v17_final_main, "/10,", v17_final_lower, "/5; fixed", v17_final_fixed, "/10,", v17_final_fixed_lower, "/5; unseen", v17_final_unseen, "/10,", v17_final_unseen_lower, "/5")
