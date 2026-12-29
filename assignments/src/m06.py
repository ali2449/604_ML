SPEC = dict(
    num=6,
    file="Module6.html",
    nb_name="Module06_Assignment.ipynb",
    title="Predict Customer Churn: Compare Classifiers and Choose a Threshold",
    points=100,
    est_time="5 to 6 hours",
    datasets=[("data/m04_messy_customers.csv",
               "The customer file from Module 4 (615 rows). The setup cell cleans it for you. Target: <code>churned</code> (1 = the customer left, about 35%).")],
    overview="A subscription company wants to call customers who are likely to leave and offer them a discount. "
             "You will train and compare seven classifiers, evaluate them with the right metrics, and choose a decision threshold based on what a wrong prediction costs.",
    objectives=[
        "Train and tune logistic regression, KNN, Naive Bayes, SVM, decision trees and ensembles in leak-free pipelines.",
        "Read a confusion matrix and compute precision, recall, F1 and ROC AUC.",
        "Explain why accuracy can mislead, and compare models on several metrics.",
        "Choose a classification threshold from business costs.",
    ],
    setup_code='''import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, cross_validate, GridSearchCV, StratifiedKFold
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.metrics import (confusion_matrix, classification_report, precision_score, recall_score,
                             f1_score, roc_auc_score, roc_curve, precision_recall_curve)

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m04_messy_customers.csv").drop_duplicates()
# Cleaning from Module 4
df["city"] = df["city"].str.strip().str.title().str.replace("Winston Salem", "Winston-Salem")
df["plan"] = df["plan"].str.strip().str.title()
df.loc[df["age"] > 100, "age"] = np.nan
df["tenure_days"] = (pd.Timestamp("2026-01-01") - pd.to_datetime(df["signup_date"], format="mixed")).dt.days

numeric = ["age", "income", "monthly_spend", "support_calls", "tenure_days"]
categorical = ["city", "plan"]
X, y = df[numeric + categorical], df["churned"]
print(X.shape, f"churn rate {y.mean():.1%}")''',
    tasks=[
        dict(title="Explore and set up", points=10,
             text="Understand the target before modeling.",
             items=["Show the churn rate overall, by <code>plan</code> and by number of <code>support_calls</code>.",
                    "Split 75/25 with <code>stratify=y</code> and <code>random_state=42</code>.",
                    "Build the preprocessing <code>ColumnTransformer</code> (impute + scale numeric, impute + one-hot categorical).",
                    "Report the majority-class baseline's accuracy and recall on churners."],
             code='''# 1.1 Churn rate overall, by plan, by support calls
# TODO

# 1.2 Stratified split
X_train, X_test, y_train, y_test = None, None, None, None  # TODO

# 1.3 Preprocessing
prep = None  # TODO

# 1.4 Majority-class baseline
# TODO: DummyClassifier(strategy="most_frequent")'''),
        dict(title="Train seven classifiers", points=25,
             text="Use 5-fold stratified cross-validation on the training set for every model.",
             items=["Logistic regression, KNN, Gaussian Naive Bayes, SVM (RBF, with <code>probability=True</code>), decision tree, random forest and gradient boosting, each in a <code>Pipeline</code> with <code>prep</code>.",
                    "For each, record mean CV accuracy, precision, recall, F1 and ROC AUC in one table.",
                    "Tune at least KNN (<code>n_neighbors</code>) and the decision tree (<code>max_depth</code>) with <code>GridSearchCV</code> scored by ROC AUC."],
             code='''cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scoring = ["accuracy", "precision", "recall", "f1", "roc_auc"]

models = {
    # TODO: "Logistic regression": LogisticRegression(max_iter=1000), ...
}

results = []
# TODO: for each model, cross_validate(Pipeline([("prep", prep), ("clf", model)]), X_train, y_train, cv=cv, scoring=scoring)

# 2.3 Grid search for KNN and the decision tree
# TODO''',
             questions=["Which model ranks first by accuracy, and is it also first by recall and ROC AUC? Why can these rankings differ?"]),
        dict(title="Read the confusion matrix", points=20,
             text="Take your best model by CV ROC AUC, refit it on the training set and predict the test set.",
             items=["Show the confusion matrix with labeled rows and columns, and the classification report.",
                    "Compute precision, recall and F1 for the churn class by hand from the four cells, and check them against scikit-learn.",
                    "Plot the ROC curve and report the test ROC AUC."],
             code='''# 3.1 Best model: fit, predict, confusion matrix, report
best_model = None  # TODO

# 3.2 Precision, recall, F1 by hand from TN, FP, FN, TP
# TODO

# 3.3 ROC curve and AUC
# TODO''',
             questions=["In this business, what does a false negative cost, and what does a false positive cost?"]),
        dict(title="Choose a threshold from costs", points=25,
             text="Suppose each churner the company keeps is worth $300 in future revenue, a retention call plus discount costs $40, "
                  "and a contacted churner stays 50% of the time.",
             items=["Write a function <code>profit(threshold)</code> that uses the test-set probabilities to compute the expected profit of contacting every customer above the threshold.",
                    "Evaluate thresholds from 0.05 to 0.95 and plot profit against threshold.",
                    "Report the best threshold, its profit, precision and recall, and compare with the default 0.5."],
             code='''proba = None  # TODO: best_model.predict_proba(X_test)[:, 1]

VALUE_SAVED, COST_CONTACT, SAVE_RATE = 300, 40, 0.5

def profit(threshold):
    """Expected profit of contacting every test customer with proba >= threshold."""
    # TODO: contacted churners earn SAVE_RATE * VALUE_SAVED; every contact costs COST_CONTACT
    return None

thresholds = np.arange(0.05, 0.96, 0.05)
# TODO: compute, plot, report the best threshold''',
             questions=["Why is the profit-maximizing threshold not 0.5? How would it move if the discount cost $100?"]),
        dict(title="Explain the model", points=20,
             text="Make the result usable by the retention team.",
             items=["For logistic regression, list the coefficients (after one-hot encoding) and interpret the two strongest in terms of odds.",
                    "For the random forest, show a feature-importance chart.",
                    "Write a short memo (150 to 200 words) for the retention manager: who to call, how many, expected profit, and one limitation of the model."],
             code='''# 5.1 Logistic regression coefficients
# TODO

# 5.2 Random forest feature importance
# TODO''',
             questions=["Write your memo."]),
    ],
    deliverables=[
        "Your completed <code>Module06_Assignment.ipynb</code>, run from top to bottom with all outputs showing.",
        "The model comparison table, the profit curve and the memo.",
        "All charts labeled.",
    ],
    rubric=[
        ("1. Explore and set up", 10, "Correct rates, stratified split, preprocessing and baseline."),
        ("2. Seven classifiers", 25, "All models in pipelines with stratified CV; complete metric table; two grid searches; clear answer."),
        ("3. Confusion matrix", 20, "Correct matrix and report; metrics computed by hand match; ROC curve; costs identified."),
        ("4. Threshold", 25, "Correct profit function, curve and best threshold; sensible comparison with 0.5 and sensitivity answer."),
        ("5. Explain", 20, "Correct odds interpretation, importance chart, actionable memo with a limitation."),
    ],
)
