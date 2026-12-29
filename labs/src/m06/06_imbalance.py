# title: 6. Imbalanced classes: accuracy can lie
import numpy as np
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, recall_score, precision_score, f1_score, average_precision_score

# 2% positives, like fraud or a rare disease
X, y = make_classification(n_samples=5000, n_features=10, weights=[0.98], flip_y=0.01, random_state=3)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, stratify=y, random_state=0)
print(f"Positive rate: {y.mean():.1%}\n")

models = {
    "Always 'negative'": DummyClassifier(strategy="most_frequent"),
    "Logistic regression": LogisticRegression(max_iter=1000),
    "Logistic, class_weight='balanced'": LogisticRegression(max_iter=1000, class_weight="balanced"),
}
for name, m in models.items():
    m.fit(X_tr, y_tr)
    p = m.predict(X_te)
    ap = average_precision_score(y_te, m.predict_proba(X_te)[:, 1])
    print(f"{name:<34} acc {accuracy_score(y_te, p):.3f}  precision {precision_score(y_te, p, zero_division=0):.3f}"
          f"  recall {recall_score(y_te, p):.3f}  F1 {f1_score(y_te, p):.3f}  PR-AUC {ap:.3f}")
