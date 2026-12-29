# title: 1. Filter methods: variance and correlation
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.feature_selection import VarianceThreshold

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "breast_cancer_wisconsin.csv")
X = df.drop(columns=["id", "diagnosis"])

vt = VarianceThreshold(threshold=0.001).fit(X)
print("Near-constant features removed:", list(X.columns[~vt.get_support()]))

corr = X.corr().abs()
upper = corr.where(np.triu(np.ones(corr.shape, dtype=bool), k=1))
to_drop = [c for c in upper.columns if (upper[c] > 0.95).any()]
print(f"\nFeatures with |r| > 0.95 to an earlier feature ({len(to_drop)}):", to_drop)

plt.figure(figsize=(7, 6))
plt.imshow(corr.values, cmap="viridis")
plt.colorbar(label="|correlation|")
plt.title("Radius, perimeter and area move together")
plt.xticks([]); plt.yticks([]); plt.show()
