# title: 7. Numbers for a one-page summary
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

d = live.copy(); d.loc[d.creatinine > 20, "creatinine"] /= 88.4
d["p"] = model.predict_proba(d[NUM + CAT])[:, 1]
thr = np.quantile(model.predict_proba(train[NUM + CAT])[:, 1], 0.85)
flag = d.p >= thr
reached = int((flag & (d[TARGET] == 1)).sum())
print(f"on the list: {int(flag.sum())} patients; readmitted: {reached / flag.sum():.0%} vs {d[TARGET].mean():.0%} overall")
for eff in (0.15, 0.25, 0.35):
    net = reached * eff * 12_000 - flag.sum() * 400
    print(f"program effect {eff:.0%}: about {reached * eff:.0f} readmissions avoided, net savings about ${net / 1000:,.0f}k")
print("\nWrite the bottom line first, in the audience's units, with the range.")
