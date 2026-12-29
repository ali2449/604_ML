# title: 6. Prediction intervals with quantile regression and a staffing rule
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
ed = pd.read_csv(BASE_URL + "data/ed_daily_visits.csv", parse_dates=["date"]).set_index("date").asfreq("D")
y = ed["visits"]
X = pd.DataFrame({f"lag_{k}": y.shift(k) for k in (14, 21, 28, 35, 364)}, index=y.index)
X["roll28_lag14"] = y.shift(14).rolling(28).mean()
X["dow"] = y.index.day_of_week
X["sin1"], X["cos1"] = np.sin(2 * np.pi * y.index.day_of_year / 365.25), np.cos(2 * np.pi * y.index.day_of_year / 365.25)
X["t"] = np.arange(len(y))
data = X.assign(y=y).dropna()
train, test = data[data.index < "2025-10-01"], data[data.index >= "2025-10-01"]
preds = {}
for q in (0.1, 0.5, 0.8, 0.9):
    m = HistGradientBoostingRegressor(loss="quantile", quantile=q, max_iter=300, learning_rate=0.05, random_state=0)
    preds[q] = m.fit(train.drop(columns="y"), train["y"]).predict(test.drop(columns="y"))
a = test["y"].values
print(f"80% interval coverage: {np.mean((a >= preds[0.1]) & (a <= preds[0.9])):.0%}")
need = np.ceil(a / 10)                        # one nurse-shift per 10 visits
for q in (0.5, 0.8, 0.9):
    plan = np.ceil(preds[q] / 10)
    print(f"plan on the {int(q * 100)}th percentile: under-staffed on {np.mean(plan < need):.0%} of days, "
          f"{np.mean(plan - need):+.1f} shifts per day vs need")
