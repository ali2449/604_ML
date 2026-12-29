# title: 4. Wrapper method: forward sequential selection
import pandas as pd
from sklearn.feature_selection import SequentialFeatureSelector
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import cross_val_score

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "breast_cancer_wisconsin.csv")
X = df.drop(columns=["id", "diagnosis"])
y = (df["diagnosis"] == "Malignant").astype(int)

knn = make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=7))
sfs = SequentialFeatureSelector(knn, n_features_to_select=4, direction="forward", cv=5).fit(X, y)
chosen = list(X.columns[sfs.get_support()])
print("Forward selection picked:", chosen)
print(f"CV accuracy, 4 chosen features: {cross_val_score(knn, X[chosen], y, cv=5).mean():.3f}")
print(f"CV accuracy, all 30 features:   {cross_val_score(knn, X, y, cv=5).mean():.3f}")
