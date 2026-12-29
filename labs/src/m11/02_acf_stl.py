# title: 2. Autocorrelation and STL decomposition
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import STL

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
y = pd.read_csv(BASE_URL + "data/ed_daily_visits.csv", parse_dates=["date"]).set_index("date").asfreq("D")["visits"]
print("autocorrelation by lag:", {lag: round(float(y.autocorr(lag)), 3) for lag in [1, 2, 3, 6, 7, 8, 14, 21, 28]})
stl = STL(y, period=7, robust=True).fit()
fig = stl.plot(); fig.set_size_inches(10, 6); plt.tight_layout(); plt.show()
print("variance share: trend %.2f, weekly %.2f, remainder %.2f" % (stl.trend.var() / y.var(), stl.seasonal.var() / y.var(), stl.resid.var() / y.var()))
