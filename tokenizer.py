text = "hello ahmad. i am learning python and building my own ai model from scratch. one day people will use my model and pay a subscription."

chars = sorted(set(text))
vocab_size = len(chars)

stoi = {ch: i for i, ch in enumerate(chars)}
itos = {i: ch for i, ch in enumerate(chars)}

def encode(sentence):
    return [stoi[ch] for ch in sentence]

def decode(numbers):
    return "".join(itos[n] for n in numbers)

print("Vocabulary size:", vocab_size)
print("Characters:", chars)
print("stoi:", stoi)

message = "hello ahmad"
numbers = encode(message)
print("Message:", message)
print("Encoded:", numbers)
print("Decoded:", decode(numbers))

print("Full text encoded, first 30 numbers:", encode(text)[:30])