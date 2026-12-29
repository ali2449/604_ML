# title: 4. Feature scaling: standard, min-max and robust
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler, MinMaxScaler, RobustScaler

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m04_messy_customers.csv")
x = df[["income"]].dropna()

scaled = {
    "StandardScaler": StandardScaler().fit_transform(x).ravel(),
    "MinMaxScaler": MinMaxScaler().fit_transform(x).ravel(),
    "RobustScaler": RobustScaler().fit_transform(x).ravel(),
}
fig, axes = plt.subplots(1, 3, figsize=(12, 3.2))
for ax, (name, v) in zip(axes, scaled.items()):
    ax.hist(v, bins=40)
    ax.set_title(name)
    print(f"{name:<15} median {np.median(v):6.2f}  IQR {np.subtract(*np.percentile(v, [75, 25])):6.2f}  max {v.max():7.2f}")
plt.tight_layout(); plt.show()
print("A few extreme incomes squash MinMax values toward 0; RobustScaler uses the median and IQR instead.")
