data = [(1, 2), (2, 4), (3, 6), (4, 8)]

w = 0.0
learning_rate = 0.01

for step in range(101):
    total_error = 0
    gradient = 0

    for x, y in data:
        guess = w * x
        error = guess - y
        total_error = total_error + error ** 2
        gradient = gradient + 2 * x * error

    loss = total_error / len(data)
    gradient = gradient / len(data)

    if step % 20 == 0:
        print("Step", step, "w =", round(w, 3), "loss =", round(loss, 3))

    w = w - learning_rate * gradient

print("Final w:", round(w, 3))
print("Prediction for x = 5:", round(w * 5, 3))