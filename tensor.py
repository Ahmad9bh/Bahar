import torch

print("PyTorch version:", torch.__version__)

x = torch.tensor([1.0, 2.0, 3.0])
y = torch.tensor([10.0, 20.0, 30.0])

print("x + y =", x + y)
print("x * y =", x * y)
print("Mean of x =", x.mean())

w = torch.tensor(0.0, requires_grad=True)
guess = w * 3
loss = (guess - 6) ** 2
loss.backward()

print("w =", w)
print("loss =", loss)
print("gradient =", w.grad)