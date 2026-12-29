# title: 5. Comparing clusterings: silhouette, Davies-Bouldin, Calinski-Harabasz
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, AgglomerativeClustering, DBSCAN
from sklearn.mixture import GaussianMixture
from sklearn.metrics import silhouette_score, davies_bouldin_score, calinski_harabasz_score

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m07_customers.csv")
X = StandardScaler().fit_transform(df.drop(columns=["customer_id"]))

algos = {
    "K-means (k=4)": KMeans(n_clusters=4, n_init=10, random_state=0),
    "Agglomerative (ward, 4)": AgglomerativeClustering(n_clusters=4),
    "Gaussian mixture (4)": GaussianMixture(n_components=4, random_state=0),
    "DBSCAN (eps=0.9)": DBSCAN(eps=0.9, min_samples=8),
}
print(f"{'algorithm':<25}{'clusters':>9}{'silhouette':>12}{'Davies-B':>10}{'Calinski-H':>12}")
for name, a in algos.items():
    labels = a.fit_predict(X)
    k = len(set(labels)) - (1 if -1 in labels else 0)
    if k < 2:
        print(f"{name:<25}{k:>9}   (needs 2+ clusters)"); continue
    print(f"{name:<25}{k:>9}{silhouette_score(X, labels):>12.3f}{davies_bouldin_score(X, labels):>10.3f}"
          f"{calinski_harabasz_score(X, labels):>12.1f}")
print("\nHigher silhouette and Calinski-Harabasz are better; lower Davies-Bouldin is better.")
