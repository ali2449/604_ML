# title: 4. Sampling: simple random versus stratified
import pandas as pd

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m02_ab_test_ecommerce.csv")

print("Population device share:")
print(df["device"].value_counts(normalize=True).round(3), "\n")

srs = df.sample(frac=0.02, random_state=1)                     # simple random sample
strat = df.groupby("device").sample(frac=0.02, random_state=1)  # stratified by device

compare = pd.DataFrame({
    "population": df["device"].value_counts(normalize=True),
    "simple_random": srs["device"].value_counts(normalize=True),
    "stratified": strat["device"].value_counts(normalize=True),
}).round(3)
print(compare)

# Repeat many times: which method gives a steadier estimate of the conversion rate?
import numpy as np
srs_est = [df.sample(200, random_state=i)["converted"].mean() for i in range(300)]
strat_est = [df.groupby("device").sample(frac=0.02, random_state=i)["converted"].mean() for i in range(300)]
print(f"\nTrue conversion rate: {df['converted'].mean():.4f}")
print(f"SD of estimate, simple random: {np.std(srs_est):.4f}")
print(f"SD of estimate, stratified:    {np.std(strat_est):.4f}")
