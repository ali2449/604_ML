# title: 2. Domain knowledge: trip distance from coordinates
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m09_trips.csv")

def haversine_miles(lat1, lon1, lat2, lon2):
    """Great-circle distance between two points on Earth, in miles."""
    lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])
    a = np.sin((lat2 - lat1) / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2
    return 3958.8 * 2 * np.arcsin(np.sqrt(a))

df["distance_mi"] = haversine_miles(df.pickup_lat, df.pickup_lon, df.dropoff_lat, df.dropoff_lon)
print(df[["distance_mi", "fare_usd"]].describe().round(2))
print("\nCorrelation with fare:")
print(df[["pickup_lat", "pickup_lon", "dropoff_lat", "dropoff_lon", "distance_mi"]].corrwith(df["fare_usd"]).round(3))

plt.scatter(df["distance_mi"], df["fare_usd"], s=8, alpha=0.5)
plt.xlabel("distance (miles)"); plt.ylabel("fare ($)")
plt.title("One engineered feature explains most of the fare"); plt.show()
