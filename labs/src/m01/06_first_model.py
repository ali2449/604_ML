# title: 6. Your first ML model: predict house prices
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "housing_sample_dataset.csv")

features = ["size_sqft", "bedrooms", "bathrooms", "age_years", "school_rating_1to10"]
data = df.dropna(subset=features + ["price_usd"])
X, y = data[features], data["price_usd"]

# Hold out 20% of homes the model never sees while learning
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression().fit(X_train, y_train)
pred = model.predict(X_test)

baseline = [y_train.mean()] * len(y_test)   # guess the average price for every home
print(f"Baseline MAE (always guess the mean): ${mean_absolute_error(y_test, baseline):,.0f}")
print(f"Linear regression MAE:                ${mean_absolute_error(y_test, pred):,.0f}")

print("\nWhat the model learned (dollars per one-unit change):")
for name, coef in zip(features, model.coef_):
    print(f"  {name:<20} {coef:>12,.0f}")
