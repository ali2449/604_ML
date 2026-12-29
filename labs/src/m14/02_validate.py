# title: 2. Validate every batch before scoring
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn import metrics

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/readmissions.csv", parse_dates=["discharge_date"])
NUM = ["age", "adi_decile", "length_of_stay", "charlson_index", "n_medications", "prior_admits_12m",
       "days_since_last_discharge", "hemoglobin", "sodium", "creatinine", "bun", "hba1c"]
CAT = ["sex", "insurance", "admission_type", "dx_group", "discharge_disposition"]
TARGET = "readmit_30d"
train = df[df.discharge_date < "2025-01-01"].reset_index(drop=True)
live = df[df.discharge_date >= "2025-01-01"].reset_index(drop=True)
model = Pipeline([("prep", ColumnTransformer([
    ("num", make_pipeline(SimpleImputer(strategy="median", add_indicator=True), StandardScaler()), NUM),
    ("cat", OneHotEncoder(handle_unknown="ignore"), CAT)])), ("model", LogisticRegression(max_iter=2000))])
model.fit(train[NUM + CAT], train[TARGET])

SCHEMA = {"age": (18, 110), "length_of_stay": (0, 365), "charlson_index": (0, 30), "n_medications": (0, 80),
          "hemoglobin": (3, 25), "sodium": (100, 180), "creatinine": (0.1, 20), "bun": (1, 200), "hba1c": (3, 20)}
ALLOWED = {c: set(train[c].dropna().unique()) for c in CAT}
def validate(batch):
    problems = [f"missing column {c}" for c in NUM + CAT if c not in batch.columns]
    if problems: return problems
    for col, (lo, hi) in SCHEMA.items():
        bad = batch[col].notna() & ~batch[col].between(lo, hi)
        if bad.any(): problems.append(f"{col}: {bad.sum()} values outside [{lo}, {hi}], e.g. {batch.loc[bad, col].iloc[0]}")
    for col, ok in ALLOWED.items():
        new = set(batch[col].dropna().unique()) - ok
        if new: problems.append(f"{col}: unseen categories {sorted(new)}")
    return problems
for m, g in live.groupby(live.discharge_date.dt.to_period("M")):
    print(m, validate(g) or "OK")
