# title: 4. Mini-batch training (what a DataLoader does), in NumPy
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "breast_cancer_wisconsin.csv")
X = df.drop(columns=["id", "diagnosis"]).values
y = (df["diagnosis"] == "Malignant").astype(float).values.reshape(-1, 1)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)
sc = StandardScaler().fit(X_tr); X_tr, X_te = sc.transform(X_tr), sc.transform(X_te)

sigmoid = lambda z: 1 / (1 + np.exp(-z))
rng = np.random.default_rng(0)
w, b = np.zeros((X.shape[1], 1)), 0.0
batch_size, lr = 32, 0.1
for epoch in range(30):
    idx = rng.permutation(len(X_tr))                     # shuffle=True
    for start in range(0, len(idx), batch_size):         # for xb, yb in loader:
        bi = idx[start:start + batch_size]
        p = sigmoid(X_tr[bi] @ w + b)
        w -= lr * X_tr[bi].T @ (p - y_tr[bi]) / len(bi)
        b -= lr * float(np.mean(p - y_tr[bi]))
    if epoch % 10 == 9:
        p_all = sigmoid(X_tr @ w + b)
        loss = -np.mean(y_tr * np.log(p_all + 1e-9) + (1 - y_tr) * np.log(1 - p_all + 1e-9))
        print(f"epoch {epoch + 1:>2}: training loss {loss:.4f}")

acc = ((sigmoid(X_te @ w + b) > 0.5) == y_te).mean()
print(f"test accuracy {acc:.3f}")
