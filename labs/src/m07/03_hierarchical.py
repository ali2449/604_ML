# title: 3. Hierarchical clustering and the dendrogram
import pandas as pd
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import linkage, dendrogram, fcluster
from sklearn.preprocessing import StandardScaler

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m07_customers.csv")
X = StandardScaler().fit_transform(df[["annual_income_k", "spending_score"]])

Z = linkage(X, method="ward")
plt.figure(figsize=(10, 4))
dendrogram(Z, truncate_mode="lastp", p=30, leaf_rotation=90)
plt.title("Ward linkage dendrogram (last 30 merges)"); plt.ylabel("merge distance")
plt.show()

for k in [3, 4, 5]:
    labels = fcluster(Z, t=k, criterion="maxclust")
    print(f"cut into {k} clusters -> sizes {pd.Series(labels).value_counts().sort_index().tolist()}")
