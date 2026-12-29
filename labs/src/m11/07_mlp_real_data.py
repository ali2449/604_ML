# title: 7. A neural network on real data: scaling and early stopping
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "breast_cancer_wisconsin.csv")
X = df.drop(columns=["id", "diagnosis"])
y = (df["diagnosis"] == "Malignant").astype(int)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)

unscaled = MLPClassifier(hidden_layer_sizes=(16,), max_iter=500, random_state=0).fit(X_tr, y_tr)
print(f"Without scaling: test accuracy {unscaled.score(X_te, y_te):.3f}")

for hidden in [(4,), (16,), (64,), (32, 16)]:
    m = make_pipeline(StandardScaler(), MLPClassifier(hidden_layer_sizes=hidden, early_stopping=True, n_iter_no_change=30,
                                                      max_iter=1000, random_state=0)).fit(X_tr, y_tr)
    print(f"Scaled, hidden={str(hidden):<8} test accuracy {m.score(X_te, y_te):.3f}  "
          f"epochs run {m[-1].n_iter_}")
