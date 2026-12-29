SPEC = dict(
    num=4,
    file="Module4.html",
    nb_name="Module04_Assignment.ipynb",
    title="Clean and Prepare Customer Churn Data",
    points=100,
    est_time="5 to 6 hours",
    datasets=[("data/ehr_patients.csv", "Synthetic EHR patients table for the SQL task (Task 6)."), ("data/ehr_encounters.csv", "Synthetic EHR encounters (hospital stays) for Task 6."), ("data/ehr_labs.csv", "Synthetic EHR lab results for Task 6."), ("data/m04_messy_customers.csv",
               "615 synthetic customer records with typos, inconsistent categories, three date formats, missing values, duplicates and impossible values. Target: <code>churned</code>.")],
    overview="Real data arrives messy. You will audit this customer file, fix every problem you find, compare ways to fill missing values, "
             "and build a preprocessing pipeline that feeds a churn model without leaking test data into training.",
    objectives=[
        "Audit a dataset systematically for types, missing values, duplicates, inconsistent labels and impossible values.",
        "Clean text categories and parse mixed date formats.",
        "Choose between deletion and imputation strategies and measure their effect.",
        "Apply the right scaler and encoder to each column inside a leak-free scikit-learn pipeline.",
        "Pull a point-in-time-correct modeling table from relational EHR tables with SQL.",
    ],
    setup_code='''import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.impute import SimpleImputer, KNNImputer
from sklearn.preprocessing import StandardScaler, MinMaxScaler, RobustScaler, OneHotEncoder, OrdinalEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split, cross_val_score

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
raw = pd.read_csv(BASE_URL + "data/m04_messy_customers.csv")
print(raw.shape)
raw.head()''',
    tasks=[
        dict(title="Data quality audit", points=10,
             text="Write a short audit before changing anything.",
             items=["Report the data type of every column and whether it is the type it should be.",
                    "Count and percent missing per column.",
                    "Count exact duplicate rows and repeated <code>customer_id</code> values.",
                    "List every distinct spelling of <code>city</code> and <code>plan</code>.",
                    "Find impossible or suspicious values in the numeric columns (state the rule you used)."],
             code='''# 1.1 Data types
# TODO

# 1.2 Missing values: count and percent
# TODO

# 1.3 Duplicates
# TODO

# 1.4 Distinct spellings of city and plan
# TODO

# 1.5 Impossible / suspicious numeric values
# TODO''',
             questions=["Summarize the audit as a table of problems: column, problem, number of rows affected, planned fix."]),
        dict(title="Clean the data", points=20,
             text="Create a cleaned DataFrame <code>df</code> from <code>raw</code>. Do not modify <code>raw</code>.",
             items=["Remove duplicate rows.",
                    "Standardize <code>city</code> (5 cities) and <code>plan</code> (3 plans).",
                    "Parse <code>signup_date</code> into a datetime and create <code>tenure_days</code> as of 2026-01-01.",
                    "Replace impossible values (for example an age of 999) with missing values.",
                    "Print a before-and-after comparison: rows, distinct cities, distinct plans, missing values per column."],
             code='''df = raw.copy()

# 2.1 Duplicates
# TODO

# 2.2 Standardize city and plan
# TODO

# 2.3 Dates and tenure_days
# TODO: pd.to_datetime(..., format="mixed")

# 2.4 Impossible values -> NaN
# TODO

# 2.5 Before vs after summary
# TODO''',
             questions=["Which cleaning decision required the most judgment, and what would you ask the data owner to confirm?"]),
        dict(title="Compare missing-value strategies", points=15,
             text="Work with <code>age</code>, <code>income</code> and <code>monthly_spend</code>.",
             items=["Report how many rows you would lose with listwise deletion.",
                    "Impute with the mean, the median and KNN (k = 5). For <code>income</code>, compare the mean, median and standard deviation of the result to the observed (non-missing) values.",
                    "Plot the distribution of <code>income</code> under each strategy on one figure."],
             code='''num_cols = ["age", "income", "monthly_spend"]

# 3.1 Rows lost by listwise deletion
# TODO

# 3.2 Mean, median and KNN imputation; compare income summaries
# TODO

# 3.3 Plot income distributions
# TODO''',
             questions=["Which strategy would you use for each of the three columns, and why?"]),
        dict(title="Scaling and encoding", points=15,
             text="Prepare features for modeling.",
             items=["Apply <code>StandardScaler</code>, <code>MinMaxScaler</code> and <code>RobustScaler</code> to <code>income</code> and show how each handles the extreme values.",
                    "One-hot encode <code>city</code> and ordinal-encode <code>plan</code> (Basic &lt; Standard &lt; Premium). Show the resulting columns.",
                    "Explain which scaler you would use for each numeric column."],
             code='''# 4.1 Three scalers on income
# TODO

# 4.2 One-hot city, ordinal plan
# TODO''',
             questions=["Why is one-hot encoding the right choice for city but not necessarily for plan?"]),
        dict(title="Leak-free pipeline and churn model", points=25,
             text="Put everything together.",
             items=["Build a <code>ColumnTransformer</code> that imputes and scales the numeric columns (including <code>tenure_days</code> and <code>support_calls</code>) and imputes and encodes the categorical columns.",
                    "Combine it with <code>LogisticRegression</code> in a <code>Pipeline</code>. Split 75/25 with <code>stratify=y</code> and <code>random_state=42</code>.",
                    "Report test accuracy, 5-fold cross-validated accuracy, and the majority-class baseline.",
                    "Demonstrate leakage: fit a scaler on the full dataset before splitting and compare. Explain why the pipeline version is the honest one."],
             code='''numeric = ["age", "income", "monthly_spend", "support_calls", "tenure_days"]
numeric = [c for c in numeric if c in df.columns]   # tenure_days appears once Task 2.3 is done
categorical = ["city", "plan"]
X = df[numeric + categorical]
y = df["churned"]

# 5.1 ColumnTransformer
prep = None  # TODO

# 5.2 Pipeline + split
model = None  # TODO

# 5.3 Accuracy, CV accuracy, baseline
# TODO

# 5.4 Leakage demonstration
# TODO''',
             questions=["In your own words, what is data leakage, and how does a Pipeline prevent it during cross-validation?"]),
        dict(title="SQL: build a modeling table from EHR tables", points=15,
             text="Use the three synthetic EHR tables (<code>data/ehr_patients.csv</code>, <code>data/ehr_encounters.csv</code>, <code>data/ehr_labs.csv</code>) loaded into SQLite, as in Section 0 of the module.",
             items=["Write one query that returns one row per encounter with: patient age at admission, insurance, diagnosis group, length of stay, hemoglobin and creatinine (pivoted from the labs table), the number of admissions in the 180 days <b>before</b> the admission, and the 30-day readmission label.",
                    "Profile the creatinine units with a GROUP BY query and convert any results in umol/L to mg/dL (divide by 88.4) in your query.",
                    "Check your readmission labels against <code>data/readmissions.csv</code> (same encounters, same label)."],
             code='''import sqlite3
con = sqlite3.connect(":memory:")
for name in ["patients", "encounters", "labs"]:
    pd.read_csv(BASE_URL + f"data/ehr_{name}.csv").to_sql(name, con, index=False)

# 6.1 One query for the modeling table
sql = """
-- TODO
"""

# 6.2 Unit profile and conversion
# TODO

# 6.3 Check against data/readmissions.csv
# TODO''',
             questions=["Why must the prior-admissions feature use only earlier admissions, while the label may use later ones?"]),
    ],
    deliverables=[
        "Your completed <code>Module04_Assignment.ipynb</code>, run from top to bottom with all outputs showing.",
        "The audit table (Task 1) and all written answers in the <b>Your answer</b> cells.",
        "Your cleaned DataFrame saved as <code>customers_clean.csv</code> (add one line at the end of Task 2 to save it) and uploaded to Canvas with the notebook.",
    ],
    rubric=[
        ("1. Audit", 10, "Every problem type found with correct counts; clear audit table."),
        ("2. Cleaning", 20, "All fixes applied correctly without changing <code>raw</code>; correct before/after summary; thoughtful answer."),
        ("3. Missing values", 15, "Correct deletion count and three imputations compared numerically and visually; justified choices."),
        ("4. Scaling and encoding", 15, "Scalers compared on the outliers; correct encoders and explanation."),
        ("5. Pipeline", 25, "Working leak-free pipeline, correct metrics against a baseline, clear leakage demonstration and explanation."),
        ("6. SQL extract", 15, "Correct joins, window functions and point-in-time feature; clear check against the course file."),
    ],
)
