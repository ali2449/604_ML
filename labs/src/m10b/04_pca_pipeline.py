# title: 4. PCA before a classifier: how many components do we need?
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "breast_cancer_wisconsin.csv")
X = df.drop(columns=["id", "diagnosis"])
y = (df["diagnosis"] == "Malignant").astype(int)

ks = [1, 2, 3, 5, 8, 10, 15, 20, 30]
scores = [cross_val_score(make_pipeline(StandardScaler(), PCA(n_components=k), LogisticRegression(max_iter=5000)),
                          X, y, cv=5).mean() for k in ks]
for k, s in zip(ks, scores):
    print(f"{k:>2} components -> CV accuracy {s:.3f}")
plt.plot(ks, scores, "o-"); plt.xlabel("PCA components"); plt.ylabel("CV accuracy")
plt.title("A few components carry almost all the signal"); plt.show()
