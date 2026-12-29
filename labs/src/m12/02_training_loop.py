# title: 2. The PyTorch training loop, written in NumPy
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
X = rng.uniform(0, 10, (200, 1))
y = 3.0 * X + 4.0 + rng.normal(0, 2, (200, 1))

w, b, lr = np.zeros((1, 1)), 0.0, 0.01
losses = []
for epoch in range(500):
    y_hat = X @ w + b                       # 1. forward     (model(X))
    loss = np.mean((y_hat - y) ** 2)        # 2. loss        (nn.MSELoss())
    grad_w = 2 * X.T @ (y_hat - y) / len(X) # 3. backward    (loss.backward())
    grad_b = 2 * np.mean(y_hat - y)
    w -= lr * grad_w                        # 4. update      (optimizer.step())
    b -= lr * grad_b                        #    (PyTorch also needs optimizer.zero_grad())
    losses.append(loss)

print(f"learned w = {w[0, 0]:.3f} (true 3.0), b = {b:.3f} (true 4.0), final MSE {losses[-1]:.3f}")
plt.plot(losses); plt.yscale("log"); plt.xlabel("epoch"); plt.ylabel("MSE")
plt.title("Same four steps as a PyTorch loop"); plt.show()
