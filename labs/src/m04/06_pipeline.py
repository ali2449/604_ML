# title: 6. A leak-free preprocessing pipeline with ColumnTransformer
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split, cross_val_score

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m04_messy_customers.csv").drop_duplicates()
df["city"] = df["city"].str.strip().str.title().str.replace("Winston Salem", "Winston-Salem")
df["plan"] = df["plan"].str.strip().str.title()
df.loc[df["age"] > 100, "age"] = np.nan

num = ["age", "income", "monthly_spend", "support_calls"]
cat = ["city", "plan"]
X, y = df[num + cat], df["churned"]

prep = ColumnTransformer([
    ("num", Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())]), num),
    ("cat", Pipeline([("impute", SimpleImputer(strategy="most_frequent")),
                      ("onehot", OneHotEncoder(handle_unknown="ignore"))]), cat),
])
model = Pipeline([("prep", prep), ("clf", LogisticRegression(max_iter=1000))])

X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)
model.fit(X_tr, y_tr)   # imputers and scalers learn from the training rows only
print(f"Test accuracy: {model.score(X_te, y_te):.3f}")
print(f"5-fold CV accuracy: {cross_val_score(model, X, y, cv=5).mean():.3f}")
print(f"Baseline (always 'stays'): {1 - y.mean():.3f}")
