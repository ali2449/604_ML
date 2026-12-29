# title: 4. Backpropagation and a numerical gradient check
import numpy as np

sigmoid = lambda z: 1 / (1 + np.exp(-z))
rng = np.random.default_rng(0)
x, y = np.array([0.5, 0.8]), 1.0
W1, b1 = rng.normal(0, 0.5, (3, 2)), np.zeros(3)
W2, b2 = rng.normal(0, 0.5, 3), 0.0

def loss(W1, b1, W2, b2):
    h = np.tanh(W1 @ x + b1)
    p = sigmoid(W2 @ h + b2)
    return -(y * np.log(p) + (1 - y) * np.log(1 - p))

# Backpropagation (chain rule)
h = np.tanh(W1 @ x + b1)
p = sigmoid(W2 @ h + b2)
d_z2 = p - y                         # dL/dz2 for sigmoid + cross-entropy
d_W2 = d_z2 * h
d_h = d_z2 * W2
d_z1 = d_h * (1 - h ** 2)            # tanh'(z) = 1 - tanh(z)^2
d_W1 = np.outer(d_z1, x)

# Numerical check: nudge one weight and see how the loss moves
eps = 1e-6
W1p = W1.copy(); W1p[1, 0] += eps
numeric = (loss(W1p, b1, W2, b2) - loss(W1, b1, W2, b2)) / eps
print(f"dL/dW1[1,0]  backprop {d_W1[1, 0]:.6f}   numerical {numeric:.6f}")

lr = 0.5
print(f"loss before step {loss(W1, b1, W2, b2):.4f}")
print(f"loss after  step {loss(W1 - lr * d_W1, b1, W2 - lr * d_W2, b2 - lr * d_z2):.4f}")
