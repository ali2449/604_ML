# title: 1. K-means: segment customers by income and spending
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m07_customers.csv")
X = StandardScaler().fit_transform(df[["annual_income_k", "spending_score"]])

km = KMeans(n_clusters=5, n_init=10, random_state=42).fit(X)
df["cluster"] = km.labels_
print(df.groupby("cluster")[["annual_income_k", "spending_score"]].mean().round(1))
print("Customers per cluster:", df["cluster"].value_counts().sort_index().tolist())

plt.scatter(df["annual_income_k"], df["spending_score"], c=df["cluster"], cmap="tab10", s=18)
plt.xlabel("Annual income ($k)"); plt.ylabel("Spending score (1-100)")
plt.title("K-means with k = 5"); plt.show()
