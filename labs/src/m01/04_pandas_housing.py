# title: 4. pandas: load the housing dataset and explore it
import pandas as pd

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "housing_sample_dataset.csv")

print("Rows, columns:", df.shape)
print(df.head())

print("\nMissing values per column:")
print(df.isna().sum()[df.isna().sum() > 0])

print("\nSummary of three columns:")
print(df[["price_usd", "size_sqft", "age_years"]].describe().round(1))

print("\nAverage price by neighborhood:")
print(df.groupby("neighborhood")["price_usd"].mean().sort_values(ascending=False).round(0))
