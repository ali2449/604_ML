# title: 3. PCA by hand: covariance matrix and eigenvectors
import numpy as np
from sklearn.decomposition import PCA

rng = np.random.default_rng(1)
x = rng.normal(0, 3, 200)
X = np.column_stack([x, 0.8 * x + rng.normal(0, 1, 200)])   # two correlated features
Xc = X - X.mean(axis=0)

cov = Xc.T @ Xc / (len(X) - 1)
eigvals, eigvecs = np.linalg.eigh(cov)
order = np.argsort(eigvals)[::-1]
eigvals, eigvecs = eigvals[order], eigvecs[:, order]
print("Covariance matrix:\n", cov.round(3))
print("Eigenvalues:", eigvals.round(3), "-> explained ratio", (eigvals / eigvals.sum()).round(3))
print("First eigenvector (direction of most variance):", eigvecs[:, 0].round(3))

sk = PCA().fit(X)
print("\nscikit-learn ratio:", sk.explained_variance_ratio_.round(3))
print("scikit-learn PC1:  ", sk.components_[0].round(3), "(the sign may be flipped; that is fine)")
