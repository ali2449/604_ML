# title: 7. Bootstrap confidence intervals for AUC
import numpy as np
import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/readmissions.csv", parse_dates=["discharge_date"])
dev = df[df["discharge_date"] < "2024-07-01"]
test = df[(df["discharge_date"] >= "2024-07-01") & (df["discharge_date"] < "2025-01-01")]
NUM = ["age", "adi_decile", "length_of_stay", "charlson_index", "n_medications", "prior_admits_12m",
       "days_since_last_discharge", "hemoglobin", "sodium", "creatinine", "bun", "hba1c"]
CAT = ["sex", "insurance", "admission_type", "dx_group", "discharge_disposition"]
def pre():
    return ColumnTransformer([("num", make_pipeline(SimpleImputer(strategy="median", add_indicator=True), StandardScaler()), NUM),
                              ("cat", OneHotEncoder(handle_unknown="ignore"), CAT)])
y = test["readmit_30d"].values
p1 = make_pipeline(pre(), LogisticRegression(max_iter=2000)).fit(dev[NUM + CAT], dev.readmit_30d).predict_proba(test[NUM + CAT])[:, 1]
p2 = make_pipeline(pre(), HistGradientBoostingClassifier(learning_rate=0.03, max_leaf_nodes=15, min_samples_leaf=50,
                                                          l2_regularization=5, max_iter=300, random_state=0)
                   ).fit(dev[NUM + CAT], dev.readmit_30d).predict_proba(test[NUM + CAT])[:, 1]
rng = np.random.default_rng(0)
diffs, a1s = [], []
for _ in range(300):
    i = rng.integers(0, len(y), len(y))
    a1, a2 = roc_auc_score(y[i], p1[i]), roc_auc_score(y[i], p2[i])
    a1s.append(a1); diffs.append(a1 - a2)
print(f"logistic regression AUC {roc_auc_score(y, p1):.3f}, 95% CI {np.percentile(a1s, 2.5):.3f} to {np.percentile(a1s, 97.5):.3f}")
print(f"gradient boosting AUC   {roc_auc_score(y, p2):.3f}")
lo, hi = np.percentile(diffs, [2.5, 97.5])
print(f"difference (LR - GB): {roc_auc_score(y, p1) - roc_auc_score(y, p2):.3f}, 95% CI {lo:.3f} to {hi:.3f}")
print("If the interval includes 0, the test set cannot tell the models apart.")
