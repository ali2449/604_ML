# title: 7. Data quality: one outlier and correlated features
import numpy as np
import pandas as pd

x = np.array([1, 2, 3, 4, 5], dtype=float)
y = np.array([1, 3, 2, 3, 5], dtype=float)
b1, b0 = np.polyfit(x, y, 1)
b1o, b0o = np.polyfit(np.append(x, 5.0), np.append(y, 15.0), 1)
print(f"clean data:       y = {b0:.2f} + {b1:.2f}x")
print(f"with one outlier: y = {b0o:.2f} + {b1o:.2f}x   (the slope jumps)")

# Multicollinearity: two nearly identical features make coefficients unstable
rng = np.random.default_rng(1)
size = rng.uniform(800, 3000, 200)
rooms = size / 400 + rng.normal(0, 0.05, 200)     # almost a copy of size
price = 150 * size + rng.normal(0, 20_000, 200)
X = np.column_stack([np.ones(200), size, rooms])
print("\ncorrelation(size, rooms) =", round(np.corrcoef(size, rooms)[0, 1], 4))
for seed in range(3):
    idx = np.random.default_rng(seed).choice(200, 150, replace=False)
    beta = np.linalg.lstsq(X[idx], price[idx], rcond=None)[0]
    print(f"resample {seed}: size coef {beta[1]:9.1f}, rooms coef {beta[2]:12.1f}")
