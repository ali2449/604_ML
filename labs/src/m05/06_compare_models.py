# title: 6. Compare regression models with cross-validation
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor
from sklearn.model_selection import cross_validate

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "housing_sample_dataset.csv")
feats = ["size_sqft", "bedrooms", "bathrooms", "age_years", "garage_sqft", "lot_sqft",
         "distance_to_downtown_mi", "school_rating_1to10", "has_pool", "renovated_recently"]
X, y = df[feats], df["price_usd"]

models = {
    "Linear": LinearRegression(),
    "Ridge": Ridge(alpha=1.0),
    "Lasso": Lasso(alpha=100, max_iter=20000),
    "Tree (depth 6)": DecisionTreeRegressor(max_depth=6, random_state=0),
    "Random forest": RandomForestRegressor(n_estimators=100, random_state=0),
    "Gradient boosting": HistGradientBoostingRegressor(random_state=0),
}
rows = []
for name, m in models.items():
    pipe = make_pipeline(SimpleImputer(strategy="median"), StandardScaler(), m)
    cv = cross_validate(pipe, X, y, cv=5, scoring=["neg_mean_absolute_error", "r2"])
    rows.append((name, -cv["test_neg_mean_absolute_error"].mean(), cv["test_r2"].mean()))
table = pd.DataFrame(rows, columns=["model", "MAE", "R2"]).sort_values("MAE")
table["MAE"] = table["MAE"].map("${:,.0f}".format)
print(table.round(3).to_string(index=False))
