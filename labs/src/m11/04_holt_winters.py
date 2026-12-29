# title: 4. Holt-Winters exponential smoothing
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.holtwinters import ExponentialSmoothing

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
y = pd.read_csv(BASE_URL + "data/ed_daily_visits.csv", parse_dates=["date"]).set_index("date").asfreq("D")["visits"]
hist = y[(y.index >= "2023-10-01") & (y.index < "2025-10-01")]
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    m = ExponentialSmoothing(hist, trend="add", damped_trend=True, seasonal="add", seasonal_periods=7,
                             initialization_method="estimated").fit()
print({k: round(v, 3) for k, v in m.params.items() if k.startswith("smoothing") or k == "damping_trend"})
fc = m.forecast(14)
actual = y[fc.index]
print(pd.DataFrame({"forecast": fc.round(1), "actual": actual}).to_string())
print(f"\nMAE over the 14 days: {np.mean(np.abs(actual - fc)):.2f}")
ax = y["2025-08-01":"2025-10-14"].plot(figsize=(10, 3.5), label="actual"); fc.plot(ax=ax, label="Holt-Winters forecast")
ax.legend(); plt.tight_layout(); plt.show()
