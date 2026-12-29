SPEC = dict(
    num=11,
    file="TimeSeries.html",
    nb_name="Module11_Assignment.ipynb",
    title="Forecast Next Week's Emergency Department Visits",
    points=100,
    est_time="5 to 6 hours",
    datasets=[("data/ed_daily_visits.csv", "Synthetic daily emergency department visits, 2021 to 2025, with the daily maximum temperature and a holiday flag.")],
    overview="The ED manager now plans staffing <b>7 days ahead</b> and asks for a forecast with a range. "
             "Build baselines, a classic model and an ML model for a 7-day horizon, compare them in an honest rolling backtest over "
             "July to December 2025, and recommend a forecasting method and a staffing rule.",
    objectives=[
        "Describe a time series by its trend, weekly and yearly seasons, and events.",
        "Score forecasts with MAE, RMSE, MAPE and MASE against seasonal-naive baselines.",
        "Fit Holt-Winters exponential smoothing and an ML model with leakage-free lag features matched to the horizon.",
        "Compare methods with a rolling-origin backtest and tune with TimeSeriesSplit.",
        "Produce prediction intervals, check their coverage and turn them into a staffing decision.",
    ],
    setup_code='''import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import STL
from statsmodels.tsa.holtwinters import ExponentialSmoothing
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.model_selection import TimeSeriesSplit

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
ed = pd.read_csv(BASE_URL + "data/ed_daily_visits.csv", parse_dates=["date"]).set_index("date").asfreq("D")
y = ed["visits"]
H = 7                                   # forecast horizon in days
TEST_START = "2025-07-01"               # backtest period: Jul 1 to Dec 31, 2025
print(ed.shape, y.index.min().date(), "to", y.index.max().date())''',
    tasks=[
        dict(title="Explore and decompose", points=15,
             text="Understand the series before forecasting it.",
             items=["Plot the series with a 28-day average; report mean visits by weekday and by month.",
                    "Estimate the holiday effect by comparing each holiday with the same weekday one week before and after.",
                    "Run an STL decomposition with <code>period=7</code> and report the share of variance in trend, weekly and remainder."],
             code='''# 1.1 Plot and summaries
# TODO

# 1.2 Holiday effect
# TODO

# 1.3 STL
# TODO''',
             questions=["What does the remainder share tell you about the best accuracy any forecast can reach?"]),
        dict(title="Baselines and metrics in a rolling backtest", points=20,
             text="Origins every 7 days from <code>TEST_START</code>; at each origin forecast the next 7 days using only earlier data.",
             items=["Write a <code>backtest(method)</code> function and score naive, seasonal naive (last week repeated) and the average of the last 4 same weekdays.",
                    "Report MAE, RMSE, MAPE and MASE (scale = in-sample one-week seasonal-naive MAE before <code>TEST_START</code>) in one table."],
             code='''origins = pd.date_range(TEST_START, y.index[-1], freq="7D")
# 2.1 backtest() and three baselines
# TODO

# 2.2 Metrics table
# TODO'''),
        dict(title="Holt-Winters", points=15,
             text="Fit additive Holt-Winters with a damped trend and a weekly season at every origin.",
             items=["Use the last two years of history at each origin. Add it to the metrics table.",
                    "Report the smoothing weights of the last fit and explain what a small alpha means."],
             code='''# 3.1 Holt-Winters in the backtest
# TODO''',
             questions=["Why can a model with only a weekly season not anticipate the winter flu peak?"]),
        dict(title="ML forecaster with horizon-matched features", points=25,
             text="Build a feature table for a 7-day horizon.",
             items=["Create lags of at least 7 days (for example 7, 14, 21, 28, 364), rolling means that end at least 7 days before the target day, calendar features (day of week, Fourier terms for the day of year, holiday) and a time index.",
                    "Tune one setting of <code>HistGradientBoostingRegressor</code> with <code>TimeSeriesSplit</code> on data before <code>TEST_START</code>, then fit on all of it and score the backtest period.",
                    "Show what happens to the score if you (wrongly) add <code>lag_1</code>, and explain why that result is invalid."],
             code='''# 4.1 Feature table
# TODO

# 4.2 Tuning with TimeSeriesSplit and test-period score
# TODO

# 4.3 The lag_1 leakage experiment
# TODO''',
             questions=["Is the temperature column safe to use as a feature for a 7-day forecast? What would you use instead in practice?"]),
        dict(title="Intervals and a staffing recommendation", points=25,
             text="Turn forecasts into a decision.",
             items=["Fit quantile models (10th, 50th, 80th and 90th percentiles); report the coverage of the 80% interval on the backtest period and plot the interval with the actual values.",
                    "Assume one nurse-shift per 10 visits. For plans based on the 50th, 80th and 90th percentiles, report the share of under-staffed days and the average extra shifts per day.",
                    "Write a recommendation for the ED manager (150 to 200 words): which method, which staffing percentile, the trade-off, and what extra data would improve the forecast."],
             code='''# 5.1 Quantile models and coverage
# TODO

# 5.2 Staffing trade-off table
# TODO'''),
    ],
    deliverables=[
        "Your completed <code>Module11_Assignment.ipynb</code>, run from top to bottom with all outputs showing.",
        "The metrics table with all methods, the interval plot and the staffing trade-off table.",
        "All written answers and the recommendation in the <b>Your answer</b> cells.",
    ],
    rubric=[
        ("1. Explore and decompose", 15, "Clear plots and summaries; sensible holiday estimate; correct STL shares and interpretation."),
        ("2. Baselines and backtest", 20, "Correct rolling backtest with no future data; correct metrics including MASE."),
        ("3. Holt-Winters", 15, "Correctly refit at each origin; weights explained."),
        ("4. ML forecaster", 25, "Horizon-matched features with no leakage; time-series tuning; leakage experiment explained."),
        ("5. Intervals and recommendation", 25, "Correct quantiles and coverage; staffing table; clear, honest recommendation."),
    ],
)
