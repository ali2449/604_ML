# title: 7. Compression: PCA versus a small autoencoder (MLP)
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.decomposition import PCA
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import MinMaxScaler

X = MinMaxScaler().fit_transform(load_digits().data)
k = 8                                                    # compress 64 pixels to 8 numbers

pca = PCA(n_components=k).fit(X)
X_pca = pca.inverse_transform(pca.transform(X))

ae = MLPRegressor(hidden_layer_sizes=(32, k, 32), activation="relu", max_iter=300, random_state=0).fit(X, X)
X_ae = ae.predict(X)

print(f"Reconstruction error (MSE) with {k} numbers: PCA {np.mean((X - X_pca) ** 2):.4f}, autoencoder {np.mean((X - X_ae) ** 2):.4f}")
print("A small, briefly trained autoencoder does not beat PCA here; non-linear compression pays off with more data and training.")
fig, ax = plt.subplots(3, 6, figsize=(8, 4.2))
for j in range(6):
    for i, (img, lab) in enumerate([(X, "original"), (X_pca, "PCA"), (X_ae, "autoencoder")]):
        ax[i, j].imshow(img[j].reshape(8, 8), cmap="gray_r"); ax[i, j].axis("off")
        if j == 0: ax[i, j].set_title(lab, fontsize=9, loc="left")
plt.tight_layout(); plt.show()
