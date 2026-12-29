SPEC = dict(
    num=8,
    part="A",
    file="Module12.html",
    nb_name="Module08A_Assignment.ipynb",
    title="Engineer Features to Predict Ride Fares",
    points=100,
    est_time="4 to 5 hours",
    datasets=[("data/m09_trips.csv",
               "1,500 synthetic ride-hail trips in the Raleigh area (January to June 2025): pickup time, pickup and drop-off coordinates, passengers, payment type and fare.")],
    overview="The raw columns (latitudes, longitudes, a timestamp) say little to a model on their own. "
             "You will engineer distance, time, interaction and encoded features, measure what each adds, and avoid the common traps.",
    objectives=[
        "Create date and time features, including cyclical encodings.",
        "Use domain knowledge to build a distance feature from coordinates.",
        "Apply transformations, binning, interactions and categorical encodings.",
        "Measure each feature group's contribution with a fair ablation study, without leakage.",
    ],
    setup_code='''import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, cross_val_score, KFold
from sklearn.pipeline import make_pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder, PolynomialFeatures, KBinsDiscretizer, TargetEncoder
from sklearn.linear_model import LinearRegression, RidgeCV
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
trips = pd.read_csv(BASE_URL + "data/m09_trips.csv", parse_dates=["pickup_datetime"])
print(trips.shape)
trips.head()''',
    tasks=[
        dict(title="Baseline on raw columns", points=10,
             text="Measure what you can do without feature engineering.",
             items=["Split 80/20 with <code>random_state=42</code>.",
                    "Report 5-fold CV MAE of linear regression and of <code>HistGradientBoostingRegressor</code> on the raw numeric columns only (coordinates and passenger count), plus a mean-only baseline."],
             code='''train, test = None, None  # TODO: train_test_split(trips, test_size=0.2, random_state=42)
raw_cols = ["pickup_lat", "pickup_lon", "dropoff_lat", "dropoff_lon", "passenger_count"]

# TODO: CV MAE for the mean baseline, LinearRegression and HistGradientBoostingRegressor'''),
        dict(title="Distance and direction features", points=25,
             text="Use what you know about geography.",
             items=["Write <code>haversine_miles(lat1, lon1, lat2, lon2)</code> and add <code>distance_mi</code>.",
                    "Add the Manhattan-style distance (north-south miles + east-west miles) and the travel bearing in degrees.",
                    "Add each trip's distance from downtown Raleigh (35.7796, &minus;78.6382) for pickup and drop-off.",
                    "Plot fare against distance and report the correlation of each new feature with fare."],
             code='''def haversine_miles(lat1, lon1, lat2, lon2):
    """Great-circle distance in miles."""
    # TODO
    return None

def add_geo_features(d):
    d = d.copy()
    # TODO: distance_mi, manhattan_mi, bearing_deg, pickup_from_downtown_mi, dropoff_from_downtown_mi
    return d

train_fe = add_geo_features(train) if train is not None else None
# TODO: plot and correlations''',
             questions=["Which geographic feature helps most, and why do raw latitude and longitude help so little on their own?"]),
        dict(title="Time features", points=20,
             text="When a trip happens matters.",
             items=["Add hour, day of week, weekend flag, month and a rush-hour flag (define rush hours from the data: plot average fare per mile by hour).",
                    "Add sine and cosine encodings of the hour and of the day of week.",
                    "Show average fare per mile by hour and by weekday in two labeled charts."],
             code='''def add_time_features(d):
    d = d.copy()
    # TODO: hour, weekday, is_weekend, month, rush_hour, hour_sin, hour_cos, dow_sin, dow_cos
    return d

# TODO: charts of fare per mile by hour and weekday''',
             questions=["Why is the cyclical encoding better than the raw hour number for a linear model?"]),
        dict(title="Transformations, bins, interactions and encodings", points=20,
             text="Go one step further.",
             items=["Compare models trained on <code>fare_usd</code> and on <code>log1p(fare_usd)</code> (convert predictions back before computing MAE).",
                    "Bin distance into 5 quantile bins and add an interaction between distance and rush hour.",
                    "Encode <code>payment_type</code> with one-hot and with <code>TargetEncoder</code> inside a pipeline, and compare."],
             code='''# 4.1 Raw vs log target
# TODO

# 4.2 Distance bins and distance x rush_hour interaction
# TODO

# 4.3 One-hot vs target encoding of payment_type
# TODO''',
             questions=["Which of these steps helped the linear model, and which helped the gradient boosting model? Explain the difference."]),
        dict(title="Ablation study and final test", points=25,
             text="Prove which features earn their place.",
             items=["Build a single function that creates all your features from the raw columns, so the same code runs on train and test.",
                    "Run an ablation: CV MAE for raw only, + geo, + time, + transforms/encodings, for both models. Show it as a table.",
                    "Evaluate your final model once on the test set.",
                    "Name one feature that would cause leakage if you built it (for example using the fare), and explain why."],
             code='''def build_features(d):
    """Create every engineered feature from the raw columns."""
    d = add_time_features(add_geo_features(d))
    # TODO: add your Task 4 features
    return d

# 5.2 Ablation table
# TODO

# 5.3 Final test evaluation
# TODO''',
             questions=["Summarize what you learned: which feature group mattered most, and how much did feature engineering improve MAE in dollars?"]),
    ],
    deliverables=[
        "Your completed <code>Module08A_Assignment.ipynb</code>, run from top to bottom with all outputs showing.",
        "The ablation table and all written answers.",
        "Labeled charts: fare vs distance, fare per mile by hour and weekday.",
    ],
    rubric=[
        ("1. Baseline", 10, "Correct split and three baseline scores."),
        ("2. Geo features", 25, "Correct haversine, Manhattan distance, bearing and downtown distances; plot and correlations; sound explanation."),
        ("3. Time features", 20, "All time features incl. cyclical encodings; data-driven rush-hour definition; clear charts."),
        ("4. Transforms and encodings", 20, "Log target handled correctly, bins and interaction, encoders compared inside pipelines."),
        ("5. Ablation and test", 25, "Reusable feature function, complete ablation table, one honest test result, correct leakage example."),
    ],
)
