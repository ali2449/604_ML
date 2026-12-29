# title: 3. Forward pass through a 2-3-1 network, step by step
import numpy as np

sigmoid = lambda z: 1 / (1 + np.exp(-z))
x = np.array([0.5, 0.8])

W1 = np.array([[0.2, -0.4],      # hidden neuron 1
               [0.7, 0.1],       # hidden neuron 2
               [-0.3, 0.6]])     # hidden neuron 3
b1 = np.array([0.1, -0.2, 0.05])
W2 = np.array([0.5, -0.6, 0.9])
b2 = -0.1

z1 = W1 @ x + b1
h = np.maximum(0, z1)            # ReLU in the hidden layer
z2 = W2 @ h + b2
y_hat = sigmoid(z2)

print("hidden pre-activations z1 =", z1.round(3))
print("hidden outputs (ReLU)  h  =", h.round(3))
print(f"output z2 = {z2:.4f}, probability = {y_hat:.4f}")
print("Parameters: 3*2 + 3 (layer 1) + 3 + 1 (layer 2) =", W1.size + b1.size + W2.size + 1)
