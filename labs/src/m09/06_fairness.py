# title: 6. Fairness: group metrics at the top-15% threshold
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupShuffleSplit

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/readmissions.csv", parse_dates=["discharge_date"])
df = df[df["discharge_date"] < "2025-01-01"].reset_index(drop=True)
NUM = ["age", "adi_decile", "length_of_stay", "charlson_index", "n_medications", "prior_admits_12m",
       "days_since_last_discharge", "hemoglobin", "sodium", "creatinine", "bun", "hba1c"]
CAT = ["sex", "insurance", "admission_type", "dx_group", "discharge_disposition"]
df[NUM] = df[NUM].astype(float)
_, ti = next(GroupShuffleSplit(test_size=0.30, random_state=42).split(df, groups=df.patient_id))
tp = set(df.patient_id.iloc[ti])
dev = df[~df.patient_id.isin(tp) & (df.discharge_date < "2024-07-01")].reset_index(drop=True)
test = df[df.patient_id.isin(tp) & (df.discharge_date >= "2024-07-01")].reset_index(drop=True)
def prep():
    return ColumnTransformer([("num", make_pipeline(SimpleImputer(strategy="median", add_indicator=True), StandardScaler()), NUM),
                              ("cat", OneHotEncoder(handle_unknown="ignore", drop="if_binary"), CAT)])
lr = Pipeline([("prep", prep()), ("model", LogisticRegression(max_iter=2000))]).fit(dev[NUM + CAT], dev["readmit_30d"])

p = lr.predict_proba(test[NUM + CAT])[:, 1]
thr = np.quantile(p, 0.85)
t = test.assign(p=p, flag=(p >= thr).astype(int))
def group_table(col):
    rows = []
    for g, d in t.groupby(col):
        y, f = d["readmit_30d"], d["flag"]
        tp_ = ((f == 1) & (y == 1)).sum(); fp_ = ((f == 1) & (y == 0)).sum()
        rows.append({col: g, "n": len(d), "base rate": y.mean(), "obs/pred": y.mean() / d.p.mean(), "selection": f.mean(),
                     "TPR": tp_ / max(y.sum(), 1), "FPR": fp_ / max((y == 0).sum(), 1), "PPV": tp_ / max(f.sum(), 1)})
    return pd.DataFrame(rows).round(3).to_string(index=False)
print(f"threshold {thr:.3f}\n"); print(group_table("race_ethnicity")); print(); print(group_table("insurance")); print(); print(group_table("sex"))
