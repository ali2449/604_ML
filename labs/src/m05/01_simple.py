# title: 1. Simple linear regression: price from size
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "housing_sample_dataset.csv")
X, y = df[["size_sqft"]], df["price_usd"]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression().fit(X_tr, y_tr)
pred = model.predict(X_te)
print(f"price = {model.intercept_:,.0f} + {model.coef_[0]:.1f} * size_sqft")
print(f"MAE  ${mean_absolute_error(y_te, pred):,.0f}")
print(f"RMSE ${mean_squared_error(y_te, pred) ** 0.5:,.0f}")
print(f"R^2  {r2_score(y_te, pred):.3f}")

plt.scatter(X_te, y_te / 1000, s=12, alpha=0.6, label="test homes")
xs = pd.DataFrame({"size_sqft": [X["size_sqft"].min(), X["size_sqft"].max()]})
plt.plot(xs, model.predict(xs) / 1000, color="tab:red", label="fitted line")
plt.xlabel("Size (sq ft)"); plt.ylabel("Price ($ thousands)"); plt.legend()
plt.title("Simple linear regression"); plt.show()
