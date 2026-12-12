import torch

torch.manual_seed(0)

text = (
    "hello ahmad. i am learning python. "
    "i am building my own ai model. "
    "my model learns from text. "
    "the model guesses the next letter. "
    "hello model. hello python. hello ahmad. "
) * 20

chars = sorted(set(text))
vocab_size = len(chars)
stoi = {ch: i for i, ch in enumerate(chars)}
itos = {i: ch for i, ch in enumerate(chars)}

def encode(sentence):
    return [stoi[ch] for ch in sentence]

def decode(numbers):
    return "".join(itos[n] for n in numbers)

counts = torch.zeros(vocab_size, vocab_size)

for a, b in zip(encode(text), encode(text)[1:]):
    counts[a, b] += 1

probs = (counts + 1) / (counts + 1).sum(dim=1, keepdim=True)

for ch in ["h", "a", "m"]:
    best = probs[stoi[ch]].argmax().item()
    print("After", repr(ch), "most likely next is", repr(itos[best]))

current = stoi["h"]
generated = [current]

for _ in range(100):
    next_char = torch.multinomial(probs[current], 1).item()
    generated.append(next_char)
    current = next_char

print("Generated text:")
print(decode(generated))