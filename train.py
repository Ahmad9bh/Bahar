import torch

x = torch.tensor([[1.0], [2.0], [3.0], [4.0]])
y = torch.tensor([[2.0], [4.0], [6.0], [8.0]])

model = torch.nn.Linear(1, 1)
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)
loss_fn = torch.nn.MSELoss()

for step in range(201):
    guess = model(x)
    loss = loss_fn(guess, y)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if step % 40 == 0:
        print("Step", step, "loss =", round(loss.item(), 4))

print("Weight:", round(model.weight.item(), 3))
print("Bias:", round(model.bias.item(), 3))
print("Prediction for x = 5:", round(model(torch.tensor([[5.0]])).item(), 3))