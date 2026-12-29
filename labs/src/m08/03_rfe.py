# title: 3. Wrapper method: recursive feature elimination with CV
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.feature_selection import RFECV
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import StratifiedKFold

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "breast_cancer_wisconsin.csv")
X = StandardScaler().fit_transform(df.drop(columns=["id", "diagnosis"]))
y = (df["diagnosis"] == "Malignant").astype(int)
names = df.drop(columns=["id", "diagnosis"]).columns

rfecv = RFECV(LogisticRegression(max_iter=5000), step=1, cv=StratifiedKFold(5), scoring="accuracy").fit(X, y)
scores = rfecv.cv_results_["mean_test_score"]
small = int(next(i for i, s in enumerate(scores) if s >= scores.max() - 0.01)) + 1
print(f"Best CV accuracy {scores.max():.3f} with {rfecv.n_features_} features")
print(f"Within 1 point of the best with only {small} features: {scores[small - 1]:.3f}")
plt.plot(range(1, len(scores) + 1), scores, "o-", ms=3)
plt.xlabel("number of features kept"); plt.ylabel("CV accuracy")
plt.title("RFECV: accuracy levels off after a few features"); plt.show()
