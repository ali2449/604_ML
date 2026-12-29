# title: 1. Save the whole pipeline with metadata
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

import joblib, hashlib, sklearn
p_train = model.predict_proba(train[NUM + CAT])[:, 1]
fingerprint = hashlib.sha256(pd.util.hash_pandas_object(train[NUM + CAT + [TARGET]], index=False).values.tobytes()).hexdigest()[:16]
meta = {"version": "readmit-lr-1.0.0", "trained_on": [str(train.discharge_date.min().date()), str(train.discharge_date.max().date())],
        "n_train": len(train), "data_fingerprint": fingerprint, "features": NUM + CAT,
        "threshold_top15": round(float(np.quantile(p_train, 0.85)), 4),
        "train_auc": round(metrics.roc_auc_score(train[TARGET], p_train), 4), "scikit-learn": sklearn.__version__}
joblib.dump(model, "readmit-lr-1.0.0.joblib")
json.dump(meta, open("readmit-lr-1.0.0.json", "w"), indent=2)
reloaded = joblib.load("readmit-lr-1.0.0.joblib")
print(json.dumps(meta, indent=2))
print("\nreloaded model gives identical scores:",
      np.allclose(reloaded.predict_proba(live[NUM + CAT])[:, 1], model.predict_proba(live[NUM + CAT])[:, 1]))
