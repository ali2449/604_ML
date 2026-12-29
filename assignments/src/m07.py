SPEC = dict(
    num=7,
    file="Evaluation.html",
    nb_name="Module07_Assignment.ipynb",
    title="Evaluate a Readmission Model the Way a Hospital Would",
    points=100,
    est_time="5 to 6 hours",
    datasets=[("data/readmissions.csv",
               "Synthetic hospital discharges with features known at discharge and the 30-day readmission label. Use discharges from 2023 and 2024 only. "
               "The setup cell adds two extra columns for the leakage audit.")],
    overview="The care-management director asks for a model that picks which discharged patients get a pharmacist phone call. "
             "The call program costs <b>$120 per patient</b>, prevents about <b>15%</b> of readmissions among patients who would have been readmitted, "
             "and the pharmacists can call about <b>10% of discharges</b>. A readmission costs about <b>$12,000</b>. "
             "Build, evaluate and recommend a model, with an honest estimate of how well it will do on future patients.",
    objectives=[
        "Frame a prediction problem around a decision, a prediction time and a capacity limit.",
        "Find leakage and build a split that matches deployment (grouped by patient and forward in time).",
        "Compare and tune full pipelines with patient-grouped cross-validation.",
        "Evaluate with PR-AUC, ROC-AUC, Brier score and a reliability diagram.",
        "Choose an operating threshold from costs and capacity and report it with a confidence interval.",
    ],
    setup_code='''import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.model_selection import GroupShuffleSplit, StratifiedGroupKFold, cross_validate, RandomizedSearchCV
from sklearn.calibration import calibration_curve, CalibratedClassifierCV
from sklearn import metrics

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/readmissions.csv", parse_dates=["admit_date", "discharge_date"])
df = df[df["discharge_date"] < "2025-01-01"].sort_values("discharge_date").reset_index(drop=True)

# Two candidate features for the leakage audit (Task 2). Do NOT use them in your final model.
nxt = df.groupby("patient_id")["admit_date"].shift(-1)
df["days_until_next_admission"] = (nxt - df["discharge_date"]).dt.days          # NaN if no later stay
df["n_stays_in_record"] = df.groupby("patient_id")["encounter_id"].transform("count")

NUM = ["age", "adi_decile", "length_of_stay", "charlson_index", "n_medications", "prior_admits_12m",
       "days_since_last_discharge", "hemoglobin", "sodium", "creatinine", "bun", "hba1c"]
CAT = ["sex", "insurance", "admission_type", "dx_group", "discharge_disposition"]
TARGET = "readmit_30d"
print(df.shape, "| readmission rate", round(df[TARGET].mean(), 3))''',
    tasks=[
        dict(title="Frame the problem and the baseline", points=10,
             text="Write the framing before you model.",
             items=["In a markdown cell, state: who acts on the score and how, the unit of prediction, the prediction time, the label, the capacity limit and the costs.",
                    "Compute the prevalence, the accuracy of predicting 'no readmission' for everyone, and the number of discharges per patient."],
             code='''# 1.2 Prevalence, do-nothing accuracy, discharges per patient
# TODO''',
             questions=["Why is accuracy a poor metric for this decision? Use your numbers."]),
        dict(title="Leakage audit and a deployment-like split", points=15,
             text="Decide which features could exist at discharge, then build the split you will use for the rest of the assignment.",
             items=["For <code>days_until_next_admission</code> and <code>n_stays_in_record</code>, explain in one sentence each why they leak. Fit a logistic regression pipeline with and without them on a random 75/25 row split and report both AUCs.",
                    "Build the final split: hold out 30% of patients (<code>GroupShuffleSplit</code>, <code>random_state=7</code>). Development = the other patients' discharges before 2024-07-01; test = the held-out patients' discharges from 2024-07-01. Report sizes and readmission rates."],
             code='''# 2.1 Leaky vs honest features
# TODO

# 2.2 The split used from here on
dev, test = None, None  # TODO''',
             questions=["Which kind of leakage does each feature represent, and would a grouped split have fixed it?"]),
        dict(title="Compare pipelines with grouped cross-validation", points=20,
             text="Use one <code>ColumnTransformer</code> for preprocessing and <code>StratifiedGroupKFold(5, shuffle=True, random_state=0)</code> grouped by <code>patient_id</code>.",
             items=["Cross-validate logistic regression, a random forest and <code>HistGradientBoostingClassifier</code> on the development set.",
                    "Report mean ± standard deviation of ROC-AUC and PR-AUC, and the Brier score, in one table."],
             code='''cv = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=0)
# TODO''',
             questions=["Is the best model clearly better than the others? Use the fold-to-fold spread in your answer."]),
        dict(title="Tune one model honestly", points=15,
             text="Tune the model family you think is most promising.",
             items=["Run <code>RandomizedSearchCV</code> (at least 12 settings) with the same grouped folds, scoring by average precision.",
                    "Report the best settings and CV score, and choose your final model (tuned or not). Justify the choice in two or three sentences."],
             code='''# 4.1 Random search with grouped CV
# TODO

final_model = None  # TODO: refit on the whole development set''',
             questions=["Why must the test set stay untouched during tuning?"]),
        dict(title="Test-set metrics and calibration", points=20,
             text="Now use the test set, once.",
             items=["Report ROC-AUC, PR-AUC (with the prevalence for comparison), Brier score, and precision and recall at thresholds 0.5, 0.3 and 0.2.",
                    "Plot a reliability diagram (10 quantile bins) for your final model and for the same model trained with <code>class_weight='balanced'</code> (or with oversampling).",
                    "If a model is miscalibrated, recalibrate it with <code>CalibratedClassifierCV</code> using grouped folds of the development set, and show the result."],
             code='''# 5.1 Metrics
# TODO

# 5.2 Reliability diagrams
# TODO

# 5.3 Recalibration (if needed)
# TODO''',
             questions=["Explain to a clinician, without jargon, what it means that the model is (or is not) calibrated."]),
        dict(title="Threshold, value and recommendation", points=20,
             text="Turn the model into a decision.",
             items=["Compute the cost-based threshold for the pharmacist call program by hand, and the net savings on the test set at that threshold.",
                    "Apply the capacity limit (top 10% of risk): report the threshold, precision, recall and net savings.",
                    "Bootstrap (at least 300 resamples) a 95% confidence interval for the test ROC-AUC and PR-AUC of your final model.",
                    "Write a recommendation for the director (150 to 200 words): which patients to call, what to expect, the uncertainty, and what you would check before launch."],
             code='''COST, EFFECT, READMIT_COST, CAPACITY = 120, 0.15, 12_000, 0.10
# 6.1 Cost-based threshold and savings
# TODO

# 6.2 Capacity rule
# TODO

# 6.3 Bootstrap confidence intervals
# TODO'''),
    ],
    deliverables=[
        "Your completed <code>Module07_Assignment.ipynb</code>, run from top to bottom with all outputs showing.",
        "The CV comparison table, the reliability diagram(s) and the threshold table.",
        "All written answers and the recommendation in the <b>Your answer</b> cells.",
    ],
    rubric=[
        ("1. Framing and baseline", 10, "Complete framing; correct prevalence and baseline; clear reason accuracy misleads."),
        ("2. Leakage and split", 15, "Both leaks explained and demonstrated; split built exactly as specified."),
        ("3. Grouped CV", 20, "Correct pipelines and grouped folds; complete table; spread used in the comparison."),
        ("4. Tuning", 15, "Honest search on development data only; justified final choice."),
        ("5. Metrics and calibration", 20, "Correct metrics; readable reliability diagrams; correct recalibration and plain-language explanation."),
        ("6. Threshold and recommendation", 20, "Correct hand calculation and savings; capacity rule; bootstrap CIs; clear, honest recommendation."),
    ],
)
