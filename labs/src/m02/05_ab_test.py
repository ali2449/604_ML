# title: 5. A/B test: did version B convert better?
import numpy as np
import pandas as pd
from statsmodels.stats.proportion import proportions_ztest, confint_proportions_2indep

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m02_ab_test_ecommerce.csv")

summary = df.groupby("group")["converted"].agg(conversions="sum", visitors="count", rate="mean")
print(summary, "\n")

conv = summary["conversions"].values
n = summary["visitors"].values
z, p = proportions_ztest(count=conv, nobs=n)   # H0: rate_A == rate_B
low, high = confint_proportions_2indep(conv[1], n[1], conv[0], n[0], compare="diff")

rate_a, rate_b = summary["rate"]
print(f"Lift: {rate_b - rate_a:+.4f} ({(rate_b / rate_a - 1):+.1%} relative)")
print(f"z = {z:.3f}, p-value = {p:.4f}")
print(f"95% CI for (B - A): [{low:+.4f}, {high:+.4f}]")
print("Decision at alpha = 0.05:", "reject H0" if p < 0.05 else "fail to reject H0")
