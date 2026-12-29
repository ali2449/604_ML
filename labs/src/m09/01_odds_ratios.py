# title: 1. Odds ratios of the logistic regression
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

names = [n.split("__", 1)[1] for n in lr.named_steps["prep"].get_feature_names_out()]
coef = pd.Series(lr.named_steps["model"].coef_[0], index=names)
table = pd.DataFrame({"coef": coef, "odds ratio": np.exp(coef)}).sort_values("coef")
print(table.round(3).to_string())
# By hand: what does one SD more comorbidity do to a patient with risk 0.20?
b = coef["charlson_index"]; odds = 0.20 / 0.80 * np.exp(b)
print(f"\nrisk 0.20 -> {odds / (1 + odds):.3f} with one SD (= {dev.charlson_index.std():.2f} points) more comorbidity")
