# title: 4. Ridge and Lasso: shrinking coefficients
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge, Lasso, LassoCV

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "housing_sample_dataset.csv")
num = ["size_sqft", "bedrooms", "bathrooms", "age_years", "garage_sqft", "lot_sqft",
       "distance_to_downtown_mi", "school_rating_1to10", "has_pool", "renovated_recently", "energy_efficiency_score"]
X = SimpleImputer(strategy="median").fit_transform(df[num])
X = StandardScaler().fit_transform(X)
y = df["price_usd"].values / 1000

alphas = np.logspace(-1, 3, 30)
paths = np.array([Lasso(alpha=a / 100, max_iter=20000).fit(X, y).coef_ for a in alphas])
plt.figure(figsize=(8, 4))
plt.plot(alphas / 100, paths)
plt.xscale("log"); plt.xlabel("Lasso alpha"); plt.ylabel("coefficient ($k per SD)")
plt.title("Lasso drives weak features to exactly zero"); plt.show()

cv = LassoCV(cv=5, random_state=0).fit(X, y)
print(f"Best alpha by 5-fold CV: {cv.alpha_:.3f}")
for name, c in sorted(zip(num, cv.coef_), key=lambda t: -abs(t[1])):
    print(f"  {name:<26} {c:8.2f}" + ("   <- dropped" if abs(c) < 1e-6 else ""))
