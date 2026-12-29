# title: 7. Bootstrap confidence interval for revenue per visitor
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m02_ab_test_ecommerce.csv")
a = df.loc[df.group == "A", "revenue"].values
b = df.loc[df.group == "B", "revenue"].values

rng = np.random.default_rng(42)
diffs = np.array([rng.choice(b, b.size).mean() - rng.choice(a, a.size).mean() for _ in range(2000)])
low, high = np.percentile(diffs, [2.5, 97.5])

print(f"Observed difference (B - A): ${b.mean() - a.mean():.2f} per visitor")
print(f"95% bootstrap CI: [${low:.2f}, ${high:.2f}]")
print("The interval", "includes" if low < 0 < high else "excludes", "zero.")

plt.hist(diffs, bins=40, color="tab:green", alpha=0.8)
plt.axvline(0, color="black", lw=1)
plt.axvline(low, color="red", ls="--"); plt.axvline(high, color="red", ls="--")
plt.title("Bootstrap distribution of the revenue difference")
plt.xlabel("B - A, dollars per visitor")
plt.show()
