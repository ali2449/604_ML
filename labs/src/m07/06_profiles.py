# title: 6. From clusters to customer personas
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m07_customers.csv")
features = ["age", "annual_income_k", "spending_score", "visits_per_month", "online_share"]
X = StandardScaler().fit_transform(df[features])
df["segment"] = KMeans(n_clusters=4, n_init=10, random_state=42).fit_predict(X)

profile = df.groupby("segment")[features].mean()
profile["size"] = df["segment"].value_counts().sort_index()
print(profile.round(2))

# Standardized profile: how each segment differs from the average customer
z = pd.DataFrame(X, columns=features).groupby(df["segment"]).mean()
z.T.plot.bar(figsize=(9, 3.8))
plt.axhline(0, color="black", lw=0.8)
plt.ylabel("difference from average (SD units)")
plt.title("Segment profiles"); plt.tight_layout(); plt.show()
