# title: 1. Descriptive statistics: center, spread and shape
import pandas as pd

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m02_ab_test_ecommerce.csv")
print(df.shape)
print(df.head(), "\n")

col = df["time_on_site_min"]
q1, q3 = col.quantile([0.25, 0.75])
print(f"Mean     {col.mean():6.2f} min")
print(f"Median   {col.median():6.2f} min   (mean > median means a right skew)")
print(f"Std dev  {col.std():6.2f}")
print(f"IQR      {q3 - q1:6.2f}   (Q1 = {q1:.2f}, Q3 = {q3:.2f})")
print(f"Skewness {col.skew():6.2f}")

# Revenue is zero for most visitors: the mean hides that
rev = df["revenue"]
print(f"\nShare of visitors with revenue = 0: {(rev == 0).mean():.1%}")
print(f"Mean revenue ${rev.mean():.2f}  vs  median ${rev.median():.2f}")
print("\nBy device:")
print(df.groupby("device")[["time_on_site_min", "converted", "revenue"]].mean().round(3))
