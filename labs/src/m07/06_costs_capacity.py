# title: 6. Choose a threshold from costs and capacity
import numpy as np
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/readmissions.csv", parse_dates=["discharge_date"])
dev = df[df["discharge_date"] < "2024-07-01"]
test = df[(df["discharge_date"] >= "2024-07-01") & (df["discharge_date"] < "2025-01-01")]
NUM = ["age", "adi_decile", "length_of_stay", "charlson_index", "n_medications", "prior_admits_12m",
       "days_since_last_discharge", "hemoglobin", "sodium", "creatinine", "bun", "hba1c"]
CAT = ["sex", "insurance", "admission_type", "dx_group", "discharge_disposition"]
pre = ColumnTransformer([("num", make_pipeline(SimpleImputer(strategy="median", add_indicator=True), StandardScaler()), NUM),
                         ("cat", OneHotEncoder(handle_unknown="ignore"), CAT)])
model = make_pipeline(pre, LogisticRegression(max_iter=2000)).fit(dev[NUM + CAT], dev["readmit_30d"])
y, p = test["readmit_30d"].values, model.predict_proba(test[NUM + CAT])[:, 1]

COST, EFFECT, READMIT_COST = 400, 0.25, 12_000        # change these and re-run
best_thr = COST / (EFFECT * READMIT_COST)
print(f"cost-based threshold = {COST} / ({EFFECT} x {READMIT_COST:,}) = {best_thr:.3f}\n")

def savings(thr):
    flag = p >= thr
    tp, n = int((flag & (y == 1)).sum()), int(flag.sum())
    return tp * EFFECT * READMIT_COST - n * COST, flag.mean(), tp

for thr in [0.05, 0.10, best_thr, 0.2, 0.3, 0.4]:
    net, share, tp = savings(thr)
    print(f"threshold {thr:.3f}: enroll {share:5.1%}, reach {tp:3d} readmissions, net savings ${net:>9,.0f}")
cap = 0.15
thr_cap = np.quantile(p, 1 - cap)
net, share, tp = savings(thr_cap)
print(f"\ncapacity rule (top {cap:.0%}, threshold {thr_cap:.3f}): net savings ${net:,.0f}, "
      f"precision {tp / (share * len(y)):.3f} vs base rate {y.mean():.3f}")
