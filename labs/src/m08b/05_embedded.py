# title: 5. Embedded methods: L1 penalty, tree importance and permutation importance
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.inspection import permutation_importance
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "breast_cancer_wisconsin.csv")
X = df.drop(columns=["id", "diagnosis"])
y = (df["diagnosis"] == "Malignant").astype(int)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)
sc = StandardScaler().fit(X_tr)

try:      # scikit-learn up to 1.7 (the browser lab)
    l1 = LogisticRegression(penalty="l1", solver="liblinear", C=0.1)
except TypeError:   # newer scikit-learn replaced penalty="l1" with l1_ratio=1
    l1 = LogisticRegression(l1_ratio=1, solver="liblinear", C=0.1)
l1.fit(sc.transform(X_tr), y_tr)
kept = X.columns[l1.coef_[0] != 0]
print(f"L1 logistic kept {len(kept)} of {X.shape[1]} features:", list(kept))

rf = RandomForestClassifier(n_estimators=100, random_state=0).fit(X_tr, y_tr)
imp = pd.Series(rf.feature_importances_, index=X.columns)
perm = permutation_importance(rf, X_te, y_te, n_repeats=5, random_state=0)
table = pd.DataFrame({"impurity": imp, "permutation": perm.importances_mean}).sort_values("permutation", ascending=False)
print("\nRandom forest importance (top 8):")
print(table.head(8).round(4))
