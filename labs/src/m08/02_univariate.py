# title: 2. Univariate ranking: ANOVA F-test and mutual information
import pandas as pd
from sklearn.feature_selection import SelectKBest, f_classif, mutual_info_classif

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "breast_cancer_wisconsin.csv")
X = df.drop(columns=["id", "diagnosis"])
y = (df["diagnosis"] == "Malignant").astype(int)

f_scores, _ = f_classif(X, y)
mi = mutual_info_classif(X, y, random_state=0)
rank = pd.DataFrame({"F": f_scores, "MI": mi}, index=X.columns)
print(rank.sort_values("F", ascending=False).head(10).round(3))

top = SelectKBest(f_classif, k=5).fit(X, y)
print("\nTop 5 by F-test:", list(X.columns[top.get_support()]))
print("Note: these five are strongly correlated with each other, so they carry overlapping information.")
