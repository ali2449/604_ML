# title: 4. A nightly worklist with reasons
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

prep, lr = model.named_steps["prep"], model.named_steps["model"]
names = [n.split("__", 1)[1] for n in prep.get_feature_names_out()]
dense = lambda X: X.toarray() if hasattr(X, "toarray") else X
mean_x = dense(prep.transform(train[NUM + CAT])).mean(axis=0)
threshold = np.quantile(model.predict_proba(train[NUM + CAT])[:, 1], 0.85)
onehot = np.array([n.startswith(("sex", "insurance", "admission", "dx", "discharge")) for n in names])
hidden = np.array([n.startswith(("sex", "insurance", "adi_decile", "missingindicator")) for n in names])
day = live[live.discharge_date == "2025-03-03"]
X = dense(prep.transform(day[NUM + CAT])); contrib = (X - mean_x) * lr.coef_[0]
reasons = []
for x, row in zip(X, contrib):
    ok = (row > 0) & ~hidden & (~onehot | (x == 1))
    reasons.append("; ".join(names[j] for j in np.argsort(np.where(ok, row, -np.inf))[::-1][:3] if ok[j]))
p = model.predict_proba(day[NUM + CAT])[:, 1]
worklist = day[["encounter_id", "dx_group"]].assign(risk=p.round(3), outreach=p >= threshold, top_reasons=reasons)
print(worklist.sort_values("risk", ascending=False).to_string(index=False))
