# title: 5. Beyond accuracy: ROC curve, AUC and choosing a threshold
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_curve, roc_auc_score, precision_score, recall_score

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "breast_cancer_wisconsin.csv")
X = df.drop(columns=["id", "diagnosis"])
y = (df["diagnosis"] == "Malignant").astype(int)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)

model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=5000)).fit(X_tr, y_tr)
proba = model.predict_proba(X_te)[:, 1]
print(f"ROC AUC = {roc_auc_score(y_te, proba):.4f}\n")

print("threshold  precision  recall  missed cancers")
for t in [0.5, 0.3, 0.2, 0.1]:
    p = (proba >= t).astype(int)
    missed = int(((p == 0) & (y_te == 1)).sum())
    print(f"   {t:<6}    {precision_score(y_te, p):.3f}    {recall_score(y_te, p):.3f}       {missed}")

fpr, tpr, _ = roc_curve(y_te, proba)
plt.plot(fpr, tpr, label="logistic regression")
plt.plot([0, 1], [0, 1], "k--", label="random guess")
plt.xlabel("False positive rate"); plt.ylabel("True positive rate (recall)")
plt.title("ROC curve"); plt.legend(); plt.show()
