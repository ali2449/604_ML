SPEC = dict(
    num=9,
    file="ResponsibleAI.html",
    nb_name="Module09_Assignment.ipynb",
    title="Explain, Audit and Document a Readmission Model",
    points=100,
    est_time="5 to 6 hours",
    datasets=[("data/readmissions.csv",
               "Synthetic hospital discharges, 2023 and 2024. The setup cell rebuilds the Module 7 split and fits a logistic regression and a gradient boosting pipeline for you.")],
    overview="The hospital's AI governance committee will approve the readmission model only with three things: explanations a clinician can check, "
             "a fairness audit across patient groups, and a model card. You prepare all three. SHAP runs in Colab (the notebook installs it if needed); "
             "the rest also runs in the Python Lab.",
    objectives=[
        "Interpret a logistic regression with odds ratios.",
        "Compare models with permutation importance and partial dependence, and judge whether the patterns are clinically plausible.",
        "Explain single predictions with SHAP values and check that they add up.",
        "Audit a model for fairness with group metrics, sizes and confidence intervals.",
        "Document a model with a model card for a non-technical committee.",
    ],
    setup_code='''import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import GroupShuffleSplit
from sklearn.inspection import permutation_importance, PartialDependenceDisplay
from sklearn import metrics

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/readmissions.csv", parse_dates=["discharge_date"])
df = df[df["discharge_date"] < "2025-01-01"].reset_index(drop=True)
NUM = ["age", "adi_decile", "length_of_stay", "charlson_index", "n_medications", "prior_admits_12m",
       "days_since_last_discharge", "hemoglobin", "sodium", "creatinine", "bun", "hba1c"]
CAT = ["sex", "insurance", "admission_type", "dx_group", "discharge_disposition"]
TARGET = "readmit_30d"
df[NUM] = df[NUM].astype(float)
_, ti = next(GroupShuffleSplit(test_size=0.30, random_state=42).split(df, groups=df.patient_id))
tp = set(df.patient_id.iloc[ti])
dev = df[~df.patient_id.isin(tp) & (df.discharge_date < "2024-07-01")].reset_index(drop=True)
test = df[df.patient_id.isin(tp) & (df.discharge_date >= "2024-07-01")].reset_index(drop=True)
X_dev, y_dev, X_test, y_test = dev[NUM + CAT], dev[TARGET], test[NUM + CAT], test[TARGET]

def prep():
    return ColumnTransformer([("num", make_pipeline(SimpleImputer(strategy="median", add_indicator=True), StandardScaler()), NUM),
                              ("cat", OneHotEncoder(handle_unknown="ignore", drop="if_binary"), CAT)])
lr = Pipeline([("prep", prep()), ("model", LogisticRegression(max_iter=2000))]).fit(X_dev, y_dev)
gb = Pipeline([("prep", prep()), ("model", HistGradientBoostingClassifier(learning_rate=0.03, max_leaf_nodes=15,
              min_samples_leaf=50, l2_regularization=5.0, max_iter=300, random_state=0))]).fit(X_dev, y_dev)
print("test AUC  LR", round(metrics.roc_auc_score(y_test, lr.predict_proba(X_test)[:, 1]), 3),
      "| GB", round(metrics.roc_auc_score(y_test, gb.predict_proba(X_test)[:, 1]), 3))''',
    tasks=[
        dict(title="Odds ratios", points=15,
             text="Read the logistic regression.",
             items=["Make a table of coefficients and odds ratios for all processed features, sorted by odds ratio.",
                    "For the comorbidity index, convert the odds ratio into a change in risk for a patient whose risk is 0.10, and for one whose risk is 0.40 (show the arithmetic)."],
             code='''# 1.1 Coefficients and odds ratios
# TODO

# 1.2 From odds ratio to risk, by hand and in code
# TODO''',
             questions=["Why does the same odds ratio change a 0.10 risk and a 0.40 risk by different amounts?"]),
        dict(title="Global importance and partial dependence", points=15,
             text="Compare what the two models rely on.",
             items=["Compute permutation importance (ROC-AUC, 10 repeats) on the test set for both models and plot them side by side.",
                    "Draw PDP plus ICE curves for the gradient boosting model for four numeric features of your choice."],
             code='''# 2.1 Permutation importance for both models
# TODO

# 2.2 PDP and ICE
# TODO''',
             questions=["Which effect looks clinically plausible, and which (if any) would you ask a clinician about? Why might two correlated features both look unimportant?"]),
        dict(title="Local explanations with SHAP", points=20,
             text="Explain individual predictions.",
             items=["Compute SHAP values for the gradient boosting model on the test set (<code>shap.TreeExplainer</code> on the processed features) and draw a beeswarm plot.",
                    "Pick one high-risk and one low-risk patient. For each, show a waterfall plot and check that baseline + sum of SHAP values equals the model's log-odds.",
                    "Write each explanation as one sentence a nurse could read."],
             code='''import warnings
warnings.filterwarnings("ignore", message="IProgress not found")
import sys
try:
    import shap
except ImportError:
    if sys.platform == "emscripten":      # the browser Python Lab cannot install SHAP
        shap = None
        print("SHAP is not available in the browser lab. Do Task 3 in Colab or Jupyter.")
    else:
        import subprocess
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "shap"], check=True)
        import shap
# 3.1 SHAP values and beeswarm
# TODO

# 3.2 Two patients
# TODO'''),
        dict(title="Fairness audit", points=25,
             text="Use the logistic regression at the top-15% capacity threshold.",
             items=["For race and ethnicity, insurance and sex, report per group: n, base rate, mean predicted risk, observed/predicted, selection rate, TPR, FPR and PPV.",
                    "Bootstrap (at least 300 resamples of test rows) a 95% confidence interval for the TPR of the two largest race and ethnicity groups and for their difference.",
                    "Show at least one proxy or data-quality issue with numbers (for example area deprivation or HbA1c testing by group)."],
             code='''# 4.1 Group table
# TODO

# 4.2 Bootstrap CI for TPR difference
# TODO

# 4.3 Proxy or data-quality evidence
# TODO''',
             questions=["Which fairness criterion would you prioritize for this outreach program, and why? What would you recommend to the care team?"]),
        dict(title="Model card", points=25,
             text="Write a one-page model card in a markdown cell, for a committee of clinicians and administrators.",
             items=["Sections: intended use; out-of-scope uses; data; features; performance (with CIs); calibration; fairness findings; limitations; monitoring plan; owner.",
                    "Use your numbers from this assignment and Module 7. Avoid jargon or explain it in a few words."],
             code=None,
             questions=["Your model card (one page, in this cell):"]),
    ],
    deliverables=[
        "Your completed <code>Module09_Assignment.ipynb</code>, run from top to bottom with all outputs showing.",
        "The importance plots, PDP/ICE plots, SHAP plots, the group table and the model card.",
        "All written answers in the <b>Your answer</b> cells.",
    ],
    rubric=[
        ("1. Odds ratios", 15, "Correct table; correct conversions for both baseline risks; clear explanation."),
        ("2. Importance and PDP", 15, "Both importances correct and compared; PDP/ICE plots read correctly; plausibility discussed."),
        ("3. SHAP", 20, "Correct SHAP values and plots; additivity checked; two clear plain-language explanations."),
        ("4. Fairness audit", 25, "Complete group tables; bootstrap CIs; evidence of a proxy or data issue; reasoned recommendation."),
        ("5. Model card", 25, "All sections, accurate numbers, honest limitations, readable by non-specialists."),
    ],
)
