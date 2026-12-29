# title: 3. Patient-grouped cross-validation of full pipelines
import pandas as pd
from sklearn.model_selection import StratifiedGroupKFold, cross_validate
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/readmissions.csv", parse_dates=["discharge_date"])
dev = df[df["discharge_date"] < "2024-07-01"].reset_index(drop=True)
NUM = ["age", "adi_decile", "length_of_stay", "charlson_index", "n_medications", "prior_admits_12m",
       "days_since_last_discharge", "hemoglobin", "sodium", "creatinine", "bun", "hba1c"]
CAT = ["sex", "insurance", "admission_type", "dx_group", "discharge_disposition"]
pre = ColumnTransformer([("num", make_pipeline(SimpleImputer(strategy="median", add_indicator=True), StandardScaler()), NUM),
                         ("cat", OneHotEncoder(handle_unknown="ignore"), CAT)])
cv = StratifiedGroupKFold(n_splits=3, shuffle=True, random_state=0)   # 3 folds to keep it quick in the browser
for name, model in {"logistic regression": LogisticRegression(max_iter=2000),
                    "gradient boosting": HistGradientBoostingClassifier(learning_rate=0.05, max_leaf_nodes=15, random_state=0)}.items():
    r = cross_validate(Pipeline([("prep", pre), ("model", model)]), dev[NUM + CAT], dev["readmit_30d"],
                       groups=dev["patient_id"], cv=cv, scoring=["roc_auc", "average_precision"])
    print(f"{name:20s} ROC-AUC {r['test_roc_auc'].mean():.3f} ± {r['test_roc_auc'].std():.3f} | "
          f"PR-AUC {r['test_average_precision'].mean():.3f} (random = {dev.readmit_30d.mean():.3f})")
