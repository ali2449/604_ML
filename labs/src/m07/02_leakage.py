# title: 2. Leakage: a patient-level feature that contains the answer
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, GroupShuffleSplit
from sklearn.pipeline import make_pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/readmissions.csv", parse_dates=["discharge_date"])
df = df[df["discharge_date"] < "2025-01-01"].reset_index(drop=True)
NUM = ["age", "length_of_stay", "charlson_index", "n_medications", "prior_admits_12m", "hemoglobin", "sodium", "creatinine"]
CAT = ["insurance", "dx_group", "discharge_disposition"]
# LEAKY on purpose: each patient's readmission rate over ALL their stays (includes this row's label)
df["patient_readmit_rate"] = df.groupby("patient_id")["readmit_30d"].transform("mean")

def auc(tr, te, num):
    pre = ColumnTransformer([("n", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), num),
                             ("c", OneHotEncoder(handle_unknown="ignore"), CAT)])
    m = make_pipeline(pre, LogisticRegression(max_iter=2000)).fit(df.loc[tr, num + CAT], df.loc[tr, "readmit_30d"])
    return roc_auc_score(df.loc[te, "readmit_30d"], m.predict_proba(df.loc[te, num + CAT])[:, 1])

idx = np.arange(len(df))
splits = {"random rows": train_test_split(idx, test_size=0.25, random_state=0),
          "grouped by patient": next(GroupShuffleSplit(test_size=0.25, random_state=0).split(idx, groups=df.patient_id)),
          "time-based": (idx[df.discharge_date < "2024-07-01"], idx[df.discharge_date >= "2024-07-01"])}
for name, (tr, te) in splits.items():
    print(f"{name:20s} honest AUC {auc(tr, te, NUM):.3f} | with leaky feature {auc(tr, te, NUM + ['patient_readmit_rate']):.3f}")
print("\nThe leaky feature inflates every split: only point-in-time features fix target leakage.")
