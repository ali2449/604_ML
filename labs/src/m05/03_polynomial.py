# title: 3. Polynomial regression and overfitting
import numpy as np
import matplotlib.pyplot as plt
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

rng = np.random.default_rng(0)
x = np.sort(rng.uniform(-3, 3, 60))
y = 0.5 * x ** 3 - x + rng.normal(0, 2, x.size)          # true curve is cubic
X = x.reshape(-1, 1)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=1)

degrees = range(1, 16)
train_err, test_err = [], []
for d in degrees:
    m = make_pipeline(PolynomialFeatures(d), LinearRegression()).fit(X_tr, y_tr)
    train_err.append(mean_squared_error(y_tr, m.predict(X_tr)))
    test_err.append(mean_squared_error(y_te, m.predict(X_te)))

best = degrees[int(np.argmin(test_err))]
print("Best degree by test error:", best)
plt.plot(degrees, train_err, "o-", label="train MSE")
plt.plot(degrees, test_err, "o-", label="test MSE")
plt.yscale("log"); plt.xlabel("polynomial degree"); plt.ylabel("MSE")
plt.title("Too simple underfits, too complex overfits"); plt.legend(); plt.show()
