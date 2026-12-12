import torch

torch.manual_seed(0)

group0 = torch.randn(100, 2) + torch.tensor([-2.0, -2.0])
group1 = torch.randn(100, 2) + torch.tensor([2.0, 2.0])

x = torch.cat([group0, group1])
y = torch.cat([torch.zeros(100), torch.ones(100)]).long()

order = torch.randperm(200)
x = x[order]
y = y[order]

x_train, y_train = x[:160], y[:160]
x_test, y_test = x[160:], y[160:]

model = torch.nn.Sequential(
    torch.nn.Linear(2, 16),
    torch.nn.ReLU(),
    torch.nn.Linear(16, 2)
)

optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
loss_fn = torch.nn.CrossEntropyLoss()

for step in range(201):
    guess = model(x_train)
    loss = loss_fn(guess, y_train)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if step % 50 == 0:
        print("Step", step, "loss =", round(loss.item(), 4))

with torch.no_grad():
    test_guess = model(x_test)
    predicted = test_guess.argmax(dim=1)
    correct = (predicted == y_test).sum().item()
    accuracy = correct / len(y_test) * 100
    print("Test accuracy:", round(accuracy, 1), "%")

    for point in [[2.0, 1.0], [-1.0, -2.0]]:
        result = model(torch.tensor([point])).argmax(dim=1).item()
        print("Point", point, "-> Group", result)