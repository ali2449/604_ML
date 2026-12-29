# title: 5. ML forecasting with lag and calendar features (14 days ahead)
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.ensemble import HistGradientBoostingRegressor

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
ed = pd.read_csv(BASE_URL + "data/ed_daily_visits.csv", parse_dates=["date"]).set_index("date").asfreq("D")
y = ed["visits"]
X = pd.DataFrame(index=y.index)
for k in (14, 21, 28, 35, 364):                     # no lag shorter than the 14-day horizon
    X[f"lag_{k}"] = y.shift(k)
X["roll28_lag14"] = y.shift(14).rolling(28).mean()  # window ends 14 days before the target day
X["dow"] = y.index.day_of_week
doy = y.index.day_of_year
X["sin1"], X["cos1"] = np.sin(2 * np.pi * doy / 365.25), np.cos(2 * np.pi * doy / 365.25)
X["is_holiday"] = ed["is_holiday"]
X["t"] = np.arange(len(y))
data = X.assign(y=y).dropna()
train, test = data[data.index < "2025-10-01"], data[data.index >= "2025-10-01"]
m = HistGradientBoostingRegressor(max_iter=400, learning_rate=0.05, max_leaf_nodes=15, min_samples_leaf=20, random_state=0)
m.fit(train.drop(columns="y"), train["y"])
pred = pd.Series(m.predict(test.drop(columns="y")), index=test.index)
print(f"MAE on Oct to Dec 2025: {np.mean(np.abs(test['y'] - pred)):.2f} visits")
ax = test["y"].plot(figsize=(10, 3.5), color="k", label="actual"); pred.plot(ax=ax, label="gradient boosting")
ax.legend(); plt.tight_layout(); plt.show()
