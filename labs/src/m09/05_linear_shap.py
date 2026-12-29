# title: 5. SHAP for a linear model: one patient's explanation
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

# For a linear model with independent features, SHAP value = coefficient x (value - mean value), in log-odds.
Xd = lr.named_steps["prep"].transform(dev[NUM + CAT]); Xt = lr.named_steps["prep"].transform(test[NUM + CAT])
Xd = Xd.toarray() if hasattr(Xd, "toarray") else Xd; Xt = Xt.toarray() if hasattr(Xt, "toarray") else Xt
names = [n.split("__", 1)[1] for n in lr.named_steps["prep"].get_feature_names_out()]
beta, b0 = lr.named_steps["model"].coef_[0], lr.named_steps["model"].intercept_[0]
mean_x = Xd.mean(axis=0)
p = lr.predict_proba(test[NUM + CAT])[:, 1]
i = int(np.argsort(p)[-10])                              # a high-risk patient
shap_i = pd.Series(beta * (Xt[i] - mean_x), index=names)
base = b0 + beta @ mean_x
print(test.loc[i, ["age", "dx_group", "discharge_disposition", "charlson_index", "n_medications", "hemoglobin"]].to_string())
print(f"\nbaseline log-odds {base:.3f} + sum of SHAP {shap_i.sum():.3f} = {base + shap_i.sum():.3f} -> risk {1 / (1 + np.exp(-(base + shap_i.sum()))):.3f} (model: {p[i]:.3f})")
top = shap_i.reindex(shap_i.abs().sort_values(ascending=False).index).head(8)
print("\nTop reasons (log-odds):"); print(top.round(3).to_string())
top[::-1].plot.barh(color=["tab:red" if v > 0 else "tab:blue" for v in top[::-1]], figsize=(6, 4))
plt.title("Why this patient was flagged"); plt.xlabel("SHAP value (log-odds)"); plt.tight_layout(); plt.show()
