# title: 1. Logistic regression: diagnose tumors as malignant or benign
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, classification_report

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "breast_cancer_wisconsin.csv")
X = df.drop(columns=["id", "diagnosis"])
y = (df["diagnosis"] == "Malignant").astype(int)        # 1 = malignant (the case we must catch)
print(f"{len(df)} tumors, {y.mean():.1%} malignant, {X.shape[1]} features")

X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)
model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000)).fit(X_tr, y_tr)
pred = model.predict(X_te)

print("\nConfusion matrix (rows = truth, columns = prediction):")
print(pd.DataFrame(confusion_matrix(y_te, pred), index=["benign", "malignant"], columns=["pred benign", "pred malignant"]))
print("\n", classification_report(y_te, pred, target_names=["benign", "malignant"], digits=3))

coefs = pd.Series(model[-1].coef_[0], index=X.columns).sort_values()
print("Strongest signals toward malignant:\n", coefs.tail(5).round(2))
