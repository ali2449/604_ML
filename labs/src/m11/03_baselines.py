# title: 3. Baselines and metrics in a rolling backtest
import numpy as np
import pandas as pd

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
y = pd.read_csv(BASE_URL + "data/ed_daily_visits.csv", parse_dates=["date"]).set_index("date").asfreq("D")["visits"]
TEST_START, H = "2025-10-01", 14
test_idx = y.index[y.index >= TEST_START]
origins = pd.date_range(TEST_START, test_idx[-1], freq="14D")
tr = y[y.index < TEST_START]
scale = np.mean(np.abs(tr.values[7:] - tr.values[:-7]))

def backtest(method):
    out = pd.Series(index=test_idx, dtype=float)
    for o in origins:
        d = pd.date_range(o, periods=H, freq="D").intersection(test_idx)
        out[d] = method(y[y.index < o], d)
    return out
methods = {
    "naive": lambda h, d: np.repeat(h.iloc[-1], len(d)),
    "seasonal naive": lambda h, d: [h.iloc[-7:][h.iloc[-7:].index.day_of_week == x.day_of_week].iloc[0] for x in d],
    "weekday average": lambda h, d: [h[h.index.day_of_week == x.day_of_week].iloc[-4:].mean() for x in d],
}
for name, f in methods.items():
    e = y[test_idx] - backtest(f)
    print(f"{name:16s} MAE {np.mean(np.abs(e)):6.2f} | RMSE {np.sqrt(np.mean(e**2)):6.2f} | "
          f"MAPE {100 * np.mean(np.abs(e / y[test_idx])):5.2f}% | MASE {np.mean(np.abs(e)) / scale:.2f}")
