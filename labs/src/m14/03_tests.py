# title: 3. Automated tests of code and assumptions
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

def test_scores_are_probabilities():
    p = model.predict_proba(train[NUM + CAT].head(100))[:, 1]
    assert np.all((p >= 0) & (p <= 1))
def test_missing_values_are_handled():
    row = train[NUM + CAT].head(1).copy(); row[NUM] = np.nan
    assert np.isfinite(model.predict_proba(row)[:, 1]).all()
def test_more_comorbidity_does_not_lower_risk():
    row = train[NUM + CAT].head(1)
    assert model.predict_proba(row.assign(charlson_index=8))[0, 1] > model.predict_proba(row.assign(charlson_index=1))[0, 1]
def test_unknown_category_does_not_crash():
    row = train[NUM + CAT].head(1).assign(dx_group="Brand new code")
    model.predict_proba(row)
for t in [test_scores_are_probabilities, test_missing_values_are_handled,
          test_more_comorbidity_does_not_lower_risk, test_unknown_category_does_not_crash]:
    try:
        t(); print("PASS", t.__name__)
    except AssertionError:
        print("FAIL", t.__name__)
