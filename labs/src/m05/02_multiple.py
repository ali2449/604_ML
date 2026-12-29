# title: 2. Multiple regression with a categorical feature
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import cross_val_score

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "housing_sample_dataset.csv")
num = ["size_sqft", "bedrooms", "bathrooms", "age_years", "lot_sqft", "distance_to_downtown_mi", "school_rating_1to10"]
cat = ["neighborhood"]

def make_model(num_cols, cat_cols):
    parts = [("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())]), num_cols)]
    if cat_cols:
        parts.append(("cat", OneHotEncoder(drop="first"), cat_cols))
    return Pipeline([("prep", ColumnTransformer(parts)), ("lr", LinearRegression())])

for num_cols, cat_cols, label in [(["size_sqft"], [], "size only"), (num, [], "all numeric"), (num, cat, "numeric + neighborhood")]:
    r2 = cross_val_score(make_model(num_cols, cat_cols), df[num_cols + cat_cols], df["price_usd"], cv=5, scoring="r2").mean()
    print(f"{label:<24} CV R^2 = {r2:.3f}")

model = make_model(num, cat).fit(df[num + cat], df["price_usd"])
names = model.named_steps["prep"].get_feature_names_out()
coefs = pd.Series(model.named_steps["lr"].coef_, index=names).sort_values()
print("\nCoefficients (dollars per 1 SD for numeric features, vs Downtown for neighborhoods):")
print(coefs.round(0))
