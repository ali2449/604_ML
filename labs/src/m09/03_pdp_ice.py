# title: 3. Partial dependence and ICE (gradient boosting)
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

from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.inspection import PartialDependenceDisplay
gb = Pipeline([("prep", prep()), ("model", HistGradientBoostingClassifier(learning_rate=0.03, max_leaf_nodes=15, min_samples_leaf=50,
               l2_regularization=5.0, max_iter=250, random_state=0))]).fit(dev[NUM + CAT], dev["readmit_30d"])
fig, ax = plt.subplots(1, 3, figsize=(12, 3.5))
PartialDependenceDisplay.from_estimator(gb, test[NUM + CAT].sample(250, random_state=0), ["hemoglobin", "n_medications", "creatinine"],
                                        kind="both", subsample=40, random_state=0, ax=ax, grid_resolution=30,
                                        ice_lines_kw={"alpha": 0.15}, pd_line_kw={"color": "red", "lw": 2.5})
plt.tight_layout(); plt.show()
print("Look for thresholds: anemia (hemoglobin < 10), polypharmacy (15+ medications), kidney function (creatinine > 2).")
