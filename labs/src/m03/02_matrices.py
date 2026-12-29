# title: 2. Matrices: multiplication, transpose, inverse
import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("A @ B =\n", A @ B)
print("B @ A =\n", B @ A, "\n(order matters)")
print("A * B (element-wise) =\n", A * B)
print("A transpose =\n", A.T)

det = np.linalg.det(A)
A_inv = np.linalg.inv(A)
print(f"\ndet(A) = {det:.1f}")
print("A inverse =\n", A_inv)
print("A @ A_inv =\n", np.round(A @ A_inv, 10))

# Shape rule: (rows x k) @ (k x cols) -> (rows x cols)
X = np.ones((5, 3))
w = np.array([0.5, 1.0, -2.0])
print("\n(5x3) @ (3,) ->", (X @ w).shape)
