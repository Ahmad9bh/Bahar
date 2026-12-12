import torch
from sklearn.datasets import load_digits

torch.manual_seed(0)

digits = load_digits()
x = torch.tensor(digits.data, dtype=torch.float32) / 16.0
y = torch.tensor(digits.target, dtype=torch.long)

order = torch.randperm(len(x))
x = x[order]
y = y[order]

x_train, y_train = x[:1400], y[:1400]
x_test, y_test = x[1400:], y[1400:]

model = torch.nn.Sequential(
    torch.nn.Linear(64, 64),
    torch.nn.ReLU(),
    torch.nn.Linear(64, 10)
)

optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
loss_fn = torch.nn.CrossEntropyLoss()

for epoch in range(201):
    guess = model(x_train)
    loss = loss_fn(guess, y_train)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if epoch % 50 == 0:
        print("Epoch", epoch, "loss =", round(loss.item(), 4))

with torch.no_grad():
    predicted = model(x_test).argmax(dim=1)
    correct = (predicted == y_test).sum().item()
    accuracy = correct / len(y_test) * 100
    print("Test accuracy:", round(accuracy, 1), "%")
    print("First 5 true digits:    ", y_test[:5].tolist())
    print("First 5 predicted digits:", predicted[:5].tolist())