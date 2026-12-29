# title: 2. Activation functions and their slopes
import numpy as np
import matplotlib.pyplot as plt

z = np.linspace(-5, 5, 400)
acts = {
    "sigmoid": (1 / (1 + np.exp(-z))),
    "tanh": np.tanh(z),
    "ReLU": np.maximum(0, z),
    "leaky ReLU": np.where(z > 0, z, 0.1 * z),
}
fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
for name, a in acts.items():
    ax[0].plot(z, a, label=name)
    ax[1].plot(z, np.gradient(a, z), label=name)
ax[0].set_title("activation"); ax[1].set_title("slope (gradient)")
for a in ax: a.axhline(0, color="gray", lw=0.5); a.legend()
plt.tight_layout(); plt.show()
print("Sigmoid's slope is at most 0.25 and near 0 for large |z|: stacked sigmoids learn slowly (vanishing gradients).")
