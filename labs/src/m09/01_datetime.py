# title: 1. Date and time features (including cyclical encoding)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m09_trips.csv", parse_dates=["pickup_datetime"])

t = df["pickup_datetime"]
df["hour"] = t.dt.hour
df["weekday"] = t.dt.dayofweek          # 0 = Monday
df["is_weekend"] = (df["weekday"] >= 5).astype(int)
df["rush_hour"] = df["hour"].isin([7, 8, 16, 17, 18]).astype(int)
# Hour 23 and hour 0 are neighbors: put the hour on a circle
df["hour_sin"] = np.sin(2 * np.pi * df["hour"] / 24)
df["hour_cos"] = np.cos(2 * np.pi * df["hour"] / 24)
print(df[["pickup_datetime", "hour", "weekday", "is_weekend", "rush_hour", "hour_sin", "hour_cos"]].head())

print("\nAverage fare by rush hour:", df.groupby("rush_hour")["fare_usd"].mean().round(2).to_dict())
plt.scatter(df["hour_sin"], df["hour_cos"], c=df["hour"], cmap="twilight", s=15)
plt.gca().set_aspect("equal"); plt.colorbar(label="hour")
plt.title("Cyclical encoding: 23:00 sits next to 00:00"); plt.show()
