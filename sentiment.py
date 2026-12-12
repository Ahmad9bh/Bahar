import torch

torch.manual_seed(0)

sentences = [
    "i love this movie",
    "this is great",
    "i am happy",
    "good and fun",
    "excellent work",
    "i love good food",
    "i hate this movie",
    "this is bad",
    "i am sad",
    "bad and boring",
    "terrible work",
    "i hate bad food",
]
labels = [1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0]

vocab = sorted(set(word for s in sentences for word in s.split()))
print("Vocabulary:", vocab)

def to_vector(sentence):
    words = sentence.lower().split()
    return [words.count(word) for word in vocab]

x = torch.tensor([to_vector(s) for s in sentences], dtype=torch.float32)
y = torch.tensor(labels, dtype=torch.long)

model = torch.nn.Sequential(
    torch.nn.Linear(len(vocab), 16),
    torch.nn.ReLU(),
    torch.nn.Linear(16, 2)
)

optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
loss_fn = torch.nn.CrossEntropyLoss()

for epoch in range(301):
    guess = model(x)
    loss = loss_fn(guess, y)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if epoch % 100 == 0:
        print("Epoch", epoch, "loss =", round(loss.item(), 4))

tests = [
    "i love this good movie",
    "this is bad and boring",
    "great and excellent",
    "terrible and sad",
]

with torch.no_grad():
    for sentence in tests:
        vector = torch.tensor([to_vector(sentence)], dtype=torch.float32)
        result = model(vector).argmax(dim=1).item()
        feeling = "positive" if result == 1 else "negative"
        print(sentence, "->", feeling)