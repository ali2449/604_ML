# title: 2. Choosing k: elbow method and silhouette score
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m07_customers.csv")
X = StandardScaler().fit_transform(df.drop(columns=["customer_id"]))

ks = range(2, 11)
inertia, sil = [], []
for k in ks:
    km = KMeans(n_clusters=k, n_init=10, random_state=42).fit(X)
    inertia.append(km.inertia_)
    sil.append(silhouette_score(X, km.labels_))
    print(f"k={k:<2} inertia {km.inertia_:8.1f}  silhouette {sil[-1]:.3f}")

fig, ax = plt.subplots(1, 2, figsize=(11, 3.5))
ax[0].plot(ks, inertia, "o-"); ax[0].set_title("Elbow: inertia"); ax[0].set_xlabel("k")
ax[1].plot(ks, sil, "o-", color="tab:green"); ax[1].set_title("Silhouette (higher is better)"); ax[1].set_xlabel("k")
plt.tight_layout(); plt.show()
