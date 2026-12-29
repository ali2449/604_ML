# title: 4. DBSCAN: clusters of any shape, plus noise
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.cluster import DBSCAN, KMeans
from sklearn.preprocessing import StandardScaler

X, _ = make_moons(n_samples=400, noise=0.07, random_state=0)
X = np.vstack([X, np.random.default_rng(1).uniform(-1.5, 2.5, (20, 2))])   # add noise points
X = StandardScaler().fit_transform(X)

db = DBSCAN(eps=0.3, min_samples=5).fit(X)
km = KMeans(n_clusters=2, n_init=10, random_state=0).fit(X)
print("DBSCAN clusters:", len(set(db.labels_)) - (1 if -1 in db.labels_ else 0),
      "| noise points:", int((db.labels_ == -1).sum()))

fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].scatter(X[:, 0], X[:, 1], c=km.labels_, cmap="coolwarm", s=12); ax[0].set_title("K-means (k=2): cuts the moons")
ax[1].scatter(X[:, 0], X[:, 1], c=db.labels_, cmap="viridis", s=12); ax[1].set_title("DBSCAN: follows the shapes, -1 = noise")
plt.tight_layout(); plt.show()
# Try it: change eps to 0.15 or 0.6 and see what happens.
