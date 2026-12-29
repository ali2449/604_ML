# title: 2. Fix inconsistent text categories and mixed date formats
import pandas as pd

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m04_messy_customers.csv")

print("Before:", df["city"].nunique(), "spellings of city")
df["city"] = (df["city"].str.strip().str.title()
              .str.replace("Winston Salem", "Winston-Salem", regex=False))
df["plan"] = df["plan"].str.strip().str.title()
print("After: ", df["city"].nunique(), "cities ->", sorted(df["city"].dropna().unique()))
print("Plans: ", df["plan"].value_counts(dropna=False).to_dict())

# Dates arrive in three formats; format="mixed" parses each one
df["signup_date"] = pd.to_datetime(df["signup_date"], format="mixed")
df["tenure_days"] = (pd.Timestamp("2026-01-01") - df["signup_date"]).dt.days
print(df[["signup_date", "tenure_days"]].head())
