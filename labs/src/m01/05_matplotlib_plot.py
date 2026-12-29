# title: 5. matplotlib: plot price against size
import pandas as pd
import matplotlib.pyplot as plt

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "housing_sample_dataset.csv")

fig, axes = plt.subplots(1, 2, figsize=(10, 4))

axes[0].scatter(df["size_sqft"], df["price_usd"] / 1000, s=10, alpha=0.5)
axes[0].set_xlabel("Size (sq ft)")
axes[0].set_ylabel("Price ($ thousands)")
axes[0].set_title("Bigger homes cost more")

axes[1].hist(df["price_usd"] / 1000, bins=30, color="tab:orange", edgecolor="white")
axes[1].set_xlabel("Price ($ thousands)")
axes[1].set_title("Distribution of prices")

plt.tight_layout()
plt.show()
