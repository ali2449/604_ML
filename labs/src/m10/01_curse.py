# title: 1. The curse of dimensionality: distances stop meaning much
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
dims = [2, 10, 50, 100, 500, 1000]
ratios = []
for d in dims:
    X = rng.uniform(size=(500, d))
    dist = np.linalg.norm(X[1:] - X[0], axis=1)        # distances from one point to all others
    ratios.append(dist.max() / dist.min())
    print(f"d={d:>5}: nearest {dist.min():6.2f}, farthest {dist.max():6.2f}, ratio {ratios[-1]:6.2f}")

plt.plot(dims, ratios, "o-"); plt.xscale("log")
plt.xlabel("number of dimensions"); plt.ylabel("farthest / nearest distance")
plt.title("In high dimensions every point is about equally far away"); plt.show()
