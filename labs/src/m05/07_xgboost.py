# title: 7. XGBoost regression (loads a larger package the first time)
import pandas as pd
from xgboost import XGBRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "housing_sample_dataset.csv")
feats = ["size_sqft", "bedrooms", "bathrooms", "age_years", "garage_sqft", "lot_sqft",
         "distance_to_downtown_mi", "school_rating_1to10", "has_pool", "renovated_recently"]
X_tr, X_te, y_tr, y_te = train_test_split(df[feats], df["price_usd"], test_size=0.2, random_state=42)

# XGBoost handles missing values (NaN) on its own
model = XGBRegressor(n_estimators=300, max_depth=4, learning_rate=0.05, subsample=0.9, random_state=0)
model.fit(X_tr, y_tr)
pred = model.predict(X_te)
print(f"Test MAE ${mean_absolute_error(y_te, pred):,.0f},  R^2 {r2_score(y_te, pred):.3f}")
imp = pd.Series(model.feature_importances_, index=feats).sort_values(ascending=False)
print("\nFeature importance:\n", imp.round(3))
