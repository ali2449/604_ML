SPEC = dict(
    num=14,
    file="MLOps.html",
    nb_name="Module14_Assignment.ipynb",
    title="Ship, Monitor and Brief: The Readmission Model After Launch",
    points=100,
    est_time="5 to 6 hours",
    datasets=[("data/readmissions.csv", "Synthetic discharges. Train on 2023 to 2024; treat 2025 as live data arriving after launch.")],
    overview="The readmission model went live on January 1, 2025. It is now December, and the chief medical officer wants to know whether it worked, "
             "whether it can be trusted, and what to do next. Package the model properly, build the checks that should have been running, "
             "replay 2025 month by month, and write the briefing.",
    objectives=[
        "Save a full pipeline as one versioned artifact with metadata and reload it reproducibly.",
        "Validate incoming data and write automated tests of code and clinical assumptions.",
        "Produce a ranked worklist with plain-language reasons.",
        "Detect data drift and concept drift with PSI, performance and calibration over time.",
        "Write a monitoring plan and a one-page summary for decision-makers.",
    ],
    setup_code='''import json, hashlib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import joblib, sklearn
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn import metrics

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/readmissions.csv", parse_dates=["admit_date", "discharge_date"])
NUM = ["age", "adi_decile", "length_of_stay", "charlson_index", "n_medications", "prior_admits_12m",
       "days_since_last_discharge", "hemoglobin", "sodium", "creatinine", "bun", "hba1c"]
CAT = ["sex", "insurance", "admission_type", "dx_group", "discharge_disposition"]
TARGET = "readmit_30d"
train = df[df.discharge_date < "2025-01-01"].reset_index(drop=True)
live = df[df.discharge_date >= "2025-01-01"].reset_index(drop=True)
print(len(train), "training discharges |", len(live), "live discharges in 2025")''',
    tasks=[
        dict(title="Package the model", points=15,
             text="Build one artifact that production could load.",
             items=["Fit the full pipeline (preprocessing + logistic regression or your Module 7 model) on the training data with a fixed seed.",
                    "Save it with <code>joblib</code> and save a metadata JSON: version, training dates, row count, a data fingerprint, features, training AUC, the top-15% threshold, package versions and owner.",
                    "Reload the file and show that it gives identical scores."],
             code='''# 1.1 Fit
# TODO

# 1.2 Save model + metadata
# TODO

# 1.3 Reload and compare
# TODO'''),
        dict(title="Validation and tests", points=20,
             text="Protect the model from bad inputs and bad changes.",
             items=["Write <code>validate(batch)</code> that checks required columns, plausible ranges for numeric features and unseen categories. Run it on every month of 2025 and report the results.",
                    "Write at least four test functions (for example: probabilities in [0, 1]; missing values handled; more comorbidity never lowers risk; validation catches a unit change) and run them."],
             code='''# 2.1 validate()
# TODO

# 2.2 Tests
# TODO''',
             questions=["What should the production job do with records that fail validation, and who should be told?"]),
        dict(title="A worklist with reasons", points=15,
             text="Make the output usable by the care team.",
             items=["For one day of 2025 discharges, produce a ranked worklist: encounter, diagnosis group, risk, outreach flag (top-15% threshold) and the top 3 clinical reasons (linear SHAP), in plain words.",
                    "Exclude demographic features from the reasons and explain why."],
             code='''# 3.1 Worklist
# TODO'''),
        dict(title="Replay 2025: drift and performance", points=25,
             text="Find out what happened after launch.",
             items=["Compute monthly PSI for at least five numeric features and flag values above 0.25. Plot them.",
                    "Find the cause of any alarm in the data, fix it in an ingestion function, and show PSI after the fix.",
                    "Report AUC and calibration (mean predicted vs observed) by quarter, before and after the fix, overall and for at least two diagnosis groups.",
                    "Identify any concept drift and propose what to do about it (recalibrate, retrain, or change the workflow)."],
             code='''# 4.1 Monthly PSI
# TODO

# 4.2 Fix and re-check
# TODO

# 4.3 Performance and calibration by quarter
# TODO''',
             questions=["Which problem was data drift and which was concept drift? How would you have detected each one, and how fast?"]),
        dict(title="Monitoring plan and leadership summary", points=25,
             text="Turn the analysis into decisions.",
             items=["Write a monitoring plan table: what is monitored, how often, the alert rule, and the action.",
                    "Write a one-page summary for the chief medical officer (250 words or less): bottom line first, results in patients and dollars with a range (program cost $400, readmission cost $12,000, program effect 15% to 35%), what was fixed, risks, and a clear decision request.",
                    "Include one chart that supports the bottom line, with a title that states the message."],
             code='''# 5.1 Numbers and chart for the summary
# TODO''',
             questions=["Your monitoring plan (table):", "Your one-page summary:"]),
    ],
    deliverables=[
        "Your completed <code>Module14_Assignment.ipynb</code>, run from top to bottom with all outputs showing.",
        "The saved model and metadata files are created by the notebook (no need to upload them separately).",
        "The PSI plot, the performance table, the monitoring plan and the one-page summary.",
    ],
    rubric=[
        ("1. Package", 15, "Complete metadata; reload gives identical scores; reproducible."),
        ("2. Validation and tests", 20, "Useful checks with clear messages; meaningful tests that pass; sensible handling of failures."),
        ("3. Worklist", 15, "Correct ranking and threshold; readable reasons; demographics excluded with a reason."),
        ("4. Drift and performance", 25, "Correct PSI; root cause found and fixed; performance and calibration over time; drift types explained."),
        ("5. Plan and summary", 25, "Actionable monitoring plan; concise, accurate, audience-ready summary with ranges and a decision request; a clear chart."),
    ],
)
