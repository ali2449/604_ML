# title: 5. Train a small network from scratch in NumPy
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons

X, y = make_moons(n_samples=400, noise=0.2, random_state=0)
rng = np.random.default_rng(1)
H = 8                                            # hidden units
W1, b1 = rng.normal(0, 1, (2, H)), np.zeros(H)
W2, b2 = rng.normal(0, 1, (H, 1)), np.zeros(1)
sigmoid = lambda z: 1 / (1 + np.exp(-z))
Y = y.reshape(-1, 1)

losses = []
for epoch in range(3000):
    Hh = np.tanh(X @ W1 + b1)                    # forward
    P = sigmoid(Hh @ W2 + b2)
    losses.append(-np.mean(Y * np.log(P + 1e-9) + (1 - Y) * np.log(1 - P + 1e-9)))
    dZ2 = (P - Y) / len(X)                       # backward
    dW2, db2 = Hh.T @ dZ2, dZ2.sum(0)
    dZ1 = (dZ2 @ W2.T) * (1 - Hh ** 2)
    dW1, db1 = X.T @ dZ1, dZ1.sum(0)
    for p, g in [(W1, dW1), (b1, db1), (W2, dW2), (b2, db2)]:
        p -= 1.0 * g                             # gradient descent step

acc = ((P > 0.5) == Y).mean()
print(f"final loss {losses[-1]:.3f}, training accuracy {acc:.3f}")

xx, yy = np.meshgrid(np.linspace(-2, 3, 200), np.linspace(-1.5, 2, 200))
grid = np.c_[xx.ravel(), yy.ravel()]
Z = sigmoid(np.tanh(grid @ W1 + b1) @ W2 + b2).reshape(xx.shape)
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].plot(losses); ax[0].set_title("training loss"); ax[0].set_xlabel("epoch")
ax[1].contourf(xx, yy, Z, levels=20, cmap="coolwarm", alpha=0.6)
ax[1].scatter(X[:, 0], X[:, 1], c=y, cmap="coolwarm", s=10, edgecolor="k", lw=0.2)
ax[1].set_title("learned decision boundary"); plt.tight_layout(); plt.show()
