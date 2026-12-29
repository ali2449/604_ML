# title: 6. End to end: raw columns versus engineered features
import numpy as np
import pandas as pd
from sklearn.model_selection import cross_val_score
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import LinearRegression

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m09_trips.csv", parse_dates=["pickup_datetime"])
y = df["fare_usd"]

raw = df[["pickup_lat", "pickup_lon", "dropoff_lat", "dropoff_lon", "passenger_count"]]

lat1, lon1, lat2, lon2 = (np.radians(df[c]) for c in ["pickup_lat", "pickup_lon", "dropoff_lat", "dropoff_lon"])
a = np.sin((lat2 - lat1) / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2
eng = pd.DataFrame({
    "distance_mi": 3958.8 * 2 * np.arcsin(np.sqrt(a)),
    "hour_sin": np.sin(2 * np.pi * df.pickup_datetime.dt.hour / 24),
    "hour_cos": np.cos(2 * np.pi * df.pickup_datetime.dt.hour / 24),
    "is_weekend": (df.pickup_datetime.dt.dayofweek >= 5).astype(int),
    "passenger_count": df["passenger_count"],
})

for model in [LinearRegression(), HistGradientBoostingRegressor(random_state=0)]:
    for name, X in [("raw coordinates", raw), ("engineered", eng)]:
        mae = -cross_val_score(model, X, y, cv=5, scoring="neg_mean_absolute_error").mean()
        print(f"{type(model).__name__:<30} {name:<16} MAE ${mae:5.2f}")
