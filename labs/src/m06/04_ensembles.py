# title: 4. Ensembles: random forest, AdaBoost, gradient boosting
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, AdaBoostClassifier, GradientBoostingClassifier
from sklearn.metrics import accuracy_score, recall_score

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "breast_cancer_wisconsin.csv")
X = df.drop(columns=["id", "diagnosis"])
y = (df["diagnosis"] == "Malignant").astype(int)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)

models = {
    "Random forest": RandomForestClassifier(n_estimators=200, random_state=0),
    "AdaBoost": AdaBoostClassifier(n_estimators=200, random_state=0),
    "Gradient boosting": GradientBoostingClassifier(random_state=0),
}
for name, m in models.items():
    p = m.fit(X_tr, y_tr).predict(X_te)
    print(f"{name:<18} accuracy {accuracy_score(y_te, p):.3f}  recall {recall_score(y_te, p):.3f}")

imp = pd.Series(models["Random forest"].feature_importances_, index=X.columns).nlargest(10)
imp.sort_values().plot.barh(figsize=(7, 4), title="Random forest: top 10 features")
plt.xlabel("importance"); plt.tight_layout(); plt.show()
