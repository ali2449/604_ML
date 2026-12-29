# title: 4. Transformations and binning
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import KBinsDiscretizer, PowerTransformer

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m09_trips.csv")
fare = df[["fare_usd"]]

log_fare = np.log1p(fare)
yj = PowerTransformer(method="yeo-johnson").fit_transform(fare)
print(f"skew: raw {fare['fare_usd'].skew():.2f}, log {log_fare['fare_usd'].skew():.2f}, Yeo-Johnson {pd.Series(yj.ravel()).skew():.2f}")

fig, ax = plt.subplots(1, 3, figsize=(12, 3.2))
ax[0].hist(fare, bins=40); ax[0].set_title("fare")
ax[1].hist(log_fare, bins=40); ax[1].set_title("log(1 + fare)")
ax[2].hist(yj, bins=40); ax[2].set_title("Yeo-Johnson")
plt.tight_layout(); plt.show()

kb = KBinsDiscretizer(n_bins=4, encode="ordinal", strategy="quantile", quantile_method="averaged_inverted_cdf")
df["passenger_band"] = kb.fit_transform(df[["passenger_count"]] + 0.0)
df["fare_band"] = pd.qcut(df["fare_usd"], q=4, labels=["low", "mid", "high", "top"])
print(df["fare_band"].value_counts().sort_index())
