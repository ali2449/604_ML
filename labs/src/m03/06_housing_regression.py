# title: 6. Multiple regression on the housing data
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "housing_sample_dataset.csv")
features = ["size_sqft", "bedrooms", "bathrooms", "age_years"]

# Normal equation on all rows
X = np.column_stack([np.ones(len(df)), df[features].to_numpy(dtype=float)])
y = df["price_usd"].to_numpy(dtype=float)
beta = np.linalg.solve(X.T @ X, X.T @ y)
print("Normal equation coefficients:")
for name, b in zip(["intercept"] + features, beta):
    print(f"  {name:<12} {b:>12,.1f}")

# Same model with scikit-learn, judged on held-out data
X_tr, X_te, y_tr, y_te = train_test_split(df[features], y, test_size=0.2, random_state=42)
model = LinearRegression().fit(X_tr, y_tr)
pred = model.predict(X_te)
print(f"\nTest R^2 = {r2_score(y_te, pred):.3f},  MAE = ${mean_absolute_error(y_te, pred):,.0f}")
print(f"Prediction for 1,400 sq ft, 3 BR, 2 BA, 8 years: ${model.predict(pd.DataFrame([[1400, 3, 2, 8]], columns=features))[0]:,.0f}")
