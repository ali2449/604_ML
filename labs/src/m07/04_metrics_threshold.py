# title: 4. Metrics at different thresholds, ROC and PR curves
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.pipeline import make_pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn import metrics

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

for thr in [0.5, 0.3, 0.2, 0.1]:
    pred = (p >= thr).astype(int)
    tn, fp, fn, tp = metrics.confusion_matrix(y, pred).ravel()
    print(f"threshold {thr:.1f}: flagged {pred.mean():5.1%} | precision {tp / max(tp + fp, 1):.3f} | "
          f"recall {tp / (tp + fn):.3f} | accuracy {(tp + tn) / len(y):.3f}")
print(f"\nROC-AUC {metrics.roc_auc_score(y, p):.3f} | PR-AUC {metrics.average_precision_score(y, p):.3f} "
      f"(random = {y.mean():.3f}) | Brier {metrics.brier_score_loss(y, p):.4f}")

fig, ax = plt.subplots(1, 2, figsize=(10, 4))
fpr, tpr, _ = metrics.roc_curve(y, p); ax[0].plot(fpr, tpr); ax[0].plot([0, 1], [0, 1], "k--")
ax[0].set_xlabel("false positive rate"); ax[0].set_ylabel("true positive rate (recall)"); ax[0].set_title("ROC")
prec, rec, _ = metrics.precision_recall_curve(y, p); ax[1].plot(rec, prec); ax[1].axhline(y.mean(), color="k", ls="--")
ax[1].set_xlabel("recall"); ax[1].set_ylabel("precision"); ax[1].set_title("Precision-recall")
plt.tight_layout(); plt.show()
