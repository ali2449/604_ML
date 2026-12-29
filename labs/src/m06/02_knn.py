# title: 2. K-nearest neighbors: why scaling matters
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "breast_cancer_wisconsin.csv")
X = df.drop(columns=["id", "diagnosis"])
y = (df["diagnosis"] == "Malignant").astype(int)

ks = list(range(1, 31, 2))
raw = [cross_val_score(KNeighborsClassifier(k), X, y, cv=5).mean() for k in ks]
scaled = [cross_val_score(make_pipeline(StandardScaler(), KNeighborsClassifier(k)), X, y, cv=5).mean() for k in ks]

plt.plot(ks, raw, "o-", label="raw features")
plt.plot(ks, scaled, "o-", label="standardized features")
plt.xlabel("k (number of neighbors)"); plt.ylabel("5-fold CV accuracy")
plt.title("KNN needs scaled features"); plt.legend(); plt.show()
best = ks[max(range(len(ks)), key=lambda i: scaled[i])]
print(f"Best k (scaled): {best}, accuracy {max(scaled):.3f};  best raw accuracy {max(raw):.3f}")
