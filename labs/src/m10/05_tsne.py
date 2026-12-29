# title: 5. t-SNE: a non-linear map of handwritten digits (about 20 seconds)
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE

digits = load_digits()
X, y = digits.data[:800], digits.target[:800]        # 800 images of 8x8 pixels = 64 features

pca2 = PCA(n_components=2).fit_transform(X)
tsne2 = TSNE(n_components=2, perplexity=30, init="pca", random_state=0).fit_transform(X)

fig, ax = plt.subplots(1, 2, figsize=(11, 4.5))
for a, Z, title in [(ax[0], pca2, "PCA (linear)"), (ax[1], tsne2, "t-SNE (non-linear)")]:
    sc = a.scatter(Z[:, 0], Z[:, 1], c=y, cmap="tab10", s=8)
    a.set_title(title); a.set_xticks([]); a.set_yticks([])
fig.colorbar(sc, ax=ax, label="digit")
plt.show()
print("t-SNE separates the digits far better, but its axes and distances between clusters have no meaning.")
print("UMAP (umap-learn) is not available in the browser; use the Colab notebook for it.")
