# title: 3. Missing values: drop, mean, median or KNN imputation
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer, KNNImputer

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m04_messy_customers.csv").drop_duplicates()
df.loc[df["age"] > 100, "age"] = np.nan          # 999 is a data-entry code, not an age
num = ["age", "income", "monthly_spend"]

print("Rows if we drop every incomplete row:", len(df.dropna(subset=num)), "of", len(df))

mean_imp = SimpleImputer(strategy="mean").fit_transform(df[num])
median_imp = SimpleImputer(strategy="median").fit_transform(df[num])
knn_imp = KNNImputer(n_neighbors=5).fit_transform(df[num])

print("\nIncome after imputation (mean / median):")
for name, arr in [("mean", mean_imp), ("median", median_imp), ("KNN", knn_imp)]:
    s = pd.Series(arr[:, 1])
    print(f"  {name:<7} mean {s.mean():>9,.0f}   median {s.median():>9,.0f}")
print("\nThe income column is skewed by a few huge values, so the mean fills in an inflated number.")
