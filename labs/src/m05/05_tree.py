# title: 5. Decision tree regression: depth controls complexity
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeRegressor, plot_tree
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "housing_sample_dataset.csv")
feats = ["size_sqft", "bedrooms", "bathrooms", "age_years", "distance_to_downtown_mi", "lot_sqft"]
X_tr, X_te, y_tr, y_te = train_test_split(df[feats], df["price_usd"], test_size=0.2, random_state=42)

for depth in [1, 2, 3, 5, 8, 12, None]:
    t = DecisionTreeRegressor(max_depth=depth, random_state=0).fit(X_tr, y_tr)
    print(f"max_depth={str(depth):<5} train MAE ${mean_absolute_error(y_tr, t.predict(X_tr)):>8,.0f}"
          f"   test MAE ${mean_absolute_error(y_te, t.predict(X_te)):>8,.0f}")

small = DecisionTreeRegressor(max_depth=2, random_state=0).fit(X_tr, y_tr)
plt.figure(figsize=(11, 4))
plot_tree(small, feature_names=feats, filled=True, impurity=False, precision=0, fontsize=8)
plt.title("A depth-2 tree: readable if/then rules"); plt.show()
