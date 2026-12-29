# title: 3. Interaction and polynomial features
import numpy as np
import pandas as pd
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import cross_val_score

# (a) Simulated data where a good school is worth more in a bigger house: a real interaction
rng = np.random.default_rng(0)
size = rng.uniform(800, 3500, 500)
school = rng.uniform(1, 10, 500)
price = 50_000 + 60 * size + 5_000 * school + 25 * size * school + rng.normal(0, 40_000, 500)
X_sim = pd.DataFrame({"size": size, "school": school})

base = make_pipeline(StandardScaler(), LinearRegression())
inter = make_pipeline(PolynomialFeatures(2, interaction_only=True, include_bias=False), StandardScaler(), LinearRegression())
print("Simulated data with a true size x school interaction:")
for name, m in [("original features", base), ("with interaction", inter)]:
    print(f"  {name:<18} CV R^2 = {cross_val_score(m, X_sim, price, cv=5).mean():.3f}")
print("  new column names:", list(inter[0].fit(X_sim).get_feature_names_out(["size", "school"])))

# (b) The course housing data: check, do not assume
BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "housing_sample_dataset.csv")
feats = ["size_sqft", "school_rating_1to10", "distance_to_downtown_mi", "age_years"]
print("\nCourse housing data:")
for name, steps in [("original features", []), ("with interactions", [PolynomialFeatures(2, interaction_only=True, include_bias=False)])]:
    m = make_pipeline(SimpleImputer(strategy="median"), *steps, StandardScaler(), LinearRegression())
    print(f"  {name:<18} CV R^2 = {cross_val_score(m, df[feats], df['price_usd'], cv=5).mean():.3f}")
print("Here the interactions add nothing: always test a new feature with cross-validation.")
