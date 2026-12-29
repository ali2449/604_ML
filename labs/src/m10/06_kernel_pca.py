# title: 6. Kernel PCA: unrolling curved structure
import matplotlib.pyplot as plt
from sklearn.datasets import make_circles
from sklearn.decomposition import PCA, KernelPCA

X, y = make_circles(n_samples=400, factor=0.4, noise=0.05, random_state=0)
lin = PCA(n_components=2).fit_transform(X)
kpca = KernelPCA(n_components=2, kernel="rbf", gamma=5).fit_transform(X)

fig, ax = plt.subplots(1, 3, figsize=(12, 3.6))
for a, Z, t in [(ax[0], X, "original"), (ax[1], lin, "linear PCA"), (ax[2], kpca, "RBF kernel PCA")]:
    a.scatter(Z[:, 0], Z[:, 1], c=y, cmap="coolwarm", s=10); a.set_title(t)
plt.tight_layout(); plt.show()
print("After kernel PCA, the first component alone separates the inner and outer circle.")
