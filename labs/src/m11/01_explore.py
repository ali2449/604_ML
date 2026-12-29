# title: 1. Explore: trend, weekly pattern, holidays
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
ed = pd.read_csv(BASE_URL + "data/ed_daily_visits.csv", parse_dates=["date"]).set_index("date").asfreq("D")
print(ed.tail())
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
print("\nmean visits by weekday:", ed.groupby(ed.index.day_name())["visits"].mean().reindex(days).round(1).to_dict())
print("mean visits by month:", ed.groupby(ed.index.month)["visits"].mean().round(1).to_dict())
fig, ax = plt.subplots(figsize=(10, 3.5))
ed["visits"].plot(ax=ax, lw=0.5); ed["visits"].rolling(28, center=True).mean().plot(ax=ax, color="red", lw=2)
ax.set_title("Daily ED visits and a 28-day average"); plt.tight_layout(); plt.show()
