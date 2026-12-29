# title: 1. Audit a messy dataset: types, missing values, duplicates
import pandas as pd

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m04_messy_customers.csv")

print("Shape:", df.shape)
print("\nData types:\n", df.dtypes)
missing = df.isna().sum()
print("\nMissing values (count and %):")
print(pd.DataFrame({"count": missing, "pct": (missing / len(df) * 100).round(1)})[missing > 0])
print("\nExact duplicate rows:", df.duplicated().sum())
print("Repeated customer_id:", df["customer_id"].duplicated().sum())
print("\nSuspicious values:")
print(df[["age", "income", "monthly_spend"]].describe().round(1).loc[["min", "50%", "max"]])
