# title: 5. Gradient descent: learning the line step by step
import numpy as np
import matplotlib.pyplot as plt

x = np.array([1, 2, 3, 4, 5], dtype=float)
y = np.array([1, 3, 2, 3, 5], dtype=float)

def gradient_descent(lr=0.05, n_iter=300):
    b0, b1, history = 0.0, 0.0, []
    for _ in range(n_iter):
        err = (b0 + b1 * x) - y
        b0 -= lr * 2 * err.mean()
        b1 -= lr * 2 * (err * x).mean()
        history.append((err ** 2).mean())
    return b0, b1, history

for lr in [0.01, 0.05, 0.08]:
    b0, b1, h = gradient_descent(lr)
    print(f"lr={lr:<5} -> b0={b0:.3f}, b1={b1:.3f}, final MSE={h[-1]:.4f}")
    plt.plot(h[:60], label=f"learning rate {lr}")

plt.yscale("log"); plt.xlabel("iteration"); plt.ylabel("MSE")
plt.title("Bigger steps converge faster, until they overshoot")
plt.legend(); plt.show()
# Try it: set lr to 0.1. What happens?
