# title: 2. PCA: explained variance and a 2-D view
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "breast_cancer_wisconsin.csv")
X = StandardScaler().fit_transform(df.drop(columns=["id", "diagnosis"]))
y = (df["diagnosis"] == "Malignant").astype(int)

pca = PCA().fit(X)
cum = np.cumsum(pca.explained_variance_ratio_)
print("Variance explained by PC1, PC2, PC3:", pca.explained_variance_ratio_[:3].round(3))
print("Components needed for 90% / 95% of variance:", np.argmax(cum >= 0.90) + 1, "/", np.argmax(cum >= 0.95) + 1)

Z = pca.transform(X)[:, :2]
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
ax[0].bar(range(1, 11), pca.explained_variance_ratio_[:10]); ax[0].plot(range(1, 11), cum[:10], "ro-")
ax[0].set_title("Scree plot"); ax[0].set_xlabel("component")
ax[1].scatter(Z[:, 0], Z[:, 1], c=y, cmap="coolwarm", s=10)
ax[1].set_title("30 features squeezed into 2"); ax[1].set_xlabel("PC1"); ax[1].set_ylabel("PC2")
plt.tight_layout(); plt.show()
