# title: 6. scikit-learn MLPClassifier versus logistic regression
import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_circles
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier

X, y = make_circles(n_samples=500, factor=0.5, noise=0.1, random_state=0)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=0)

models = {
    "Logistic regression": LogisticRegression(),
    "MLP (2-3-1)": MLPClassifier(hidden_layer_sizes=(3,), activation="tanh", max_iter=3000, random_state=0),
    "MLP (2-16-16-1)": MLPClassifier(hidden_layer_sizes=(16, 16), max_iter=3000, random_state=0),
}
xx, yy = np.meshgrid(np.linspace(-1.6, 1.6, 200), np.linspace(-1.6, 1.6, 200))
fig, ax = plt.subplots(1, 3, figsize=(13, 4))
for a, (name, m) in zip(ax, models.items()):
    m.fit(X_tr, y_tr)
    Z = m.predict_proba(np.c_[xx.ravel(), yy.ravel()])[:, 1].reshape(xx.shape)
    a.contourf(xx, yy, Z, levels=20, cmap="coolwarm", alpha=0.6)
    a.scatter(X_te[:, 0], X_te[:, 1], c=y_te, cmap="coolwarm", s=10, edgecolor="k", lw=0.2)
    a.set_title(f"{name}: test acc {m.score(X_te, y_te):.2f}")
plt.tight_layout(); plt.show()
