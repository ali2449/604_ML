# title: 5. Calibration: what class_weight='balanced' does to probabilities
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.pipeline import make_pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.calibration import calibration_curve
from sklearn import metrics

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/readmissions.csv", parse_dates=["discharge_date"])
dev = df[df["discharge_date"] < "2024-07-01"]
test = df[(df["discharge_date"] >= "2024-07-01") & (df["discharge_date"] < "2025-01-01")]
NUM = ["age", "adi_decile", "length_of_stay", "charlson_index", "n_medications", "prior_admits_12m",
       "days_since_last_discharge", "hemoglobin", "sodium", "creatinine", "bun", "hba1c"]
CAT = ["sex", "insurance", "admission_type", "dx_group", "discharge_disposition"]

def pipe(cw):
    pre = ColumnTransformer([("num", make_pipeline(SimpleImputer(strategy="median", add_indicator=True), StandardScaler()), NUM),
                             ("cat", OneHotEncoder(handle_unknown="ignore"), CAT)])
    return make_pipeline(pre, LogisticRegression(max_iter=2000, class_weight=cw))

y = test["readmit_30d"]
plt.figure(figsize=(5, 5)); plt.plot([0, 1], [0, 1], "k--", label="perfect")
for cw in [None, "balanced"]:
    p = pipe(cw).fit(dev[NUM + CAT], dev["readmit_30d"]).predict_proba(test[NUM + CAT])[:, 1]
    frac, mean_pred = calibration_curve(y, p, n_bins=10, strategy="quantile")
    plt.plot(mean_pred, frac, "o-", label=f"class_weight={cw}")
    print(f"class_weight={str(cw):9s} mean predicted {p.mean():.3f} vs observed {y.mean():.3f} | "
          f"AUC {metrics.roc_auc_score(y, p):.3f} | Brier {metrics.brier_score_loss(y, p):.4f}")
plt.xlabel("mean predicted risk"); plt.ylabel("observed rate"); plt.legend(); plt.title("Reliability diagram"); plt.show()
