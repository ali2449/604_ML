# title: 3. Simple linear regression by hand (least squares)
import numpy as np
import matplotlib.pyplot as plt

x = np.array([1, 2, 3, 4, 5], dtype=float)   # TV ads ($1000s)
y = np.array([1, 3, 2, 3, 5], dtype=float)   # sales ($1000s)

x_bar, y_bar = x.mean(), y.mean()
b1 = np.sum((x - x_bar) * (y - y_bar)) / np.sum((x - x_bar) ** 2)
b0 = y_bar - b1 * x_bar
print(f"slope b1 = {b1:.3f}, intercept b0 = {b0:.3f}")

y_hat = b0 + b1 * x
sse = np.sum((y - y_hat) ** 2)
r2 = 1 - sse / np.sum((y - y_bar) ** 2)
print(f"SSE = {sse:.3f}, R^2 = {r2:.3f}")

plt.scatter(x, y, s=60, zorder=3, label="data")
plt.plot(x, y_hat, color="tab:red", label=f"y = {b0:.2f} + {b1:.2f}x")
for xi, yi, yh in zip(x, y, y_hat):
    plt.plot([xi, xi], [yi, yh], color="gray", ls=":")   # residuals
plt.xlabel("TV ads ($1000s)"); plt.ylabel("Sales ($1000s)")
plt.legend(); plt.title("Least-squares line and residuals")
plt.show()
