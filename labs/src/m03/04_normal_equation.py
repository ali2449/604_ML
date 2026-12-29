# title: 4. The normal equation in matrix form
import numpy as np
from sklearn.linear_model import LinearRegression

x = np.array([1, 2, 3, 4, 5], dtype=float)
y = np.array([1, 3, 2, 3, 5], dtype=float)

X = np.column_stack([np.ones_like(x), x])   # column of 1s = intercept
XtX = X.T @ X
Xty = X.T @ y
beta = np.linalg.solve(XtX, Xty)            # solves (X^T X) beta = X^T y

print("X^T X =\n", XtX)
print("X^T y =", Xty)
print("beta (intercept, slope) =", beta.round(4))

sk = LinearRegression().fit(x.reshape(-1, 1), y)
print("scikit-learn:          ", round(sk.intercept_, 4), round(sk.coef_[0], 4))
