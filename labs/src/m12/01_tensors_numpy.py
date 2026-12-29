# title: 1. Tensors are arrays: shapes, broadcasting, matrix products (NumPy)
import numpy as np

# A PyTorch tensor behaves much like a NumPy array. torch.tensor(...) <-> np.array(...)
X = np.array([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]])     # 3 samples, 2 features
w = np.array([[0.5], [-1.0]])                           # 2 x 1 weights
b = 0.1

print("X shape:", X.shape, " w shape:", w.shape)
print("X @ w + b =\n", X @ w + b)                       # same as torch: X @ w + b
print("Broadcasting: X - X.mean(axis=0) =\n", X - X.mean(axis=0))
print("Reshape (like tensor.view):", X.reshape(2, 3).shape, " flatten:", X.ravel())
print("dtype:", X.dtype, "(PyTorch's default is float32; NumPy's is float64)")
