# title: 1. One neuron is logistic regression
import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

x = np.array([2.0, 3.0])          # inputs, e.g. hours studied and hours slept (scaled)
w = np.array([0.8, -0.4])         # weights
b = 0.1                           # bias

z = w @ x + b                     # weighted sum
a = sigmoid(z)                    # activation = predicted probability
print(f"z = 0.8*2 + (-0.4)*3 + 0.1 = {z:.2f}")
print(f"sigmoid(z) = {a:.4f}  -> predict class {int(a >= 0.5)}")

# Loss for the true label y = 1 (binary cross-entropy)
y = 1
loss = -(y * np.log(a) + (1 - y) * np.log(1 - a))
print(f"cross-entropy loss if y=1: {loss:.4f}")
# Gradient for one example: dL/dw = (a - y) * x, dL/db = (a - y)
print("dL/dw =", ((a - y) * x).round(4), " dL/db =", round(a - y, 4))
