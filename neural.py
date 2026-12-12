import torch

torch.manual_seed(0)

x = torch.tensor([[-2.0], [-1.0], [0.0], [1.0], [2.0]])
y = torch.tensor([[4.0], [1.0], [0.0], [1.0], [4.0]])

model = torch.nn.Sequential(
    torch.nn.Linear(1, 16),
    torch.nn.ReLU(),
    torch.nn.Linear(16, 1)
)

optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
loss_fn = torch.nn.MSELoss()

for step in range(501):
    guess = model(x)
    loss = loss_fn(guess, y)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if step % 100 == 0:
        print("Step", step, "loss =", round(loss.item(), 4))

for test in [0.0, 1.0, 1.5, 2.0]:
    prediction = model(torch.tensor([[test]])).item()
    print("x =", test, "prediction =", round(prediction, 3))