# title: 6. Performance and calibration after launch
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

fixed = live.copy()
fixed.loc[fixed.creatinine > 20, "creatinine"] /= 88.4          # fix the North campus unit change
for name, data in [("as received", live), ("units fixed", fixed)]:
    d = data.assign(p=model.predict_proba(data[NUM + CAT])[:, 1], q=data.discharge_date.dt.to_period("Q"))
    print(name)
    for q, g in d.groupby("q"):
        hf = g[g.dx_group == "Heart failure"]
        print(f"  {q}: AUC {metrics.roc_auc_score(g[TARGET], g.p):.3f} | observed {g[TARGET].mean():.3f} vs predicted {g.p.mean():.3f}"
              f" | heart failure observed {hf[TARGET].mean():.3f} vs predicted {hf.p.mean():.3f}")
