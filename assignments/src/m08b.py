SPEC = dict(
    num=8,
    part="B",
    file="Module8.html",
    nb_name="Module08B_Assignment.ipynb",
    title="Find the Features That Matter (and Drop the Noise)",
    points=100,
    est_time="4 to 5 hours",
    datasets=[("housing_sample_dataset.csv",
               "1,000 home sales. The setup cell adds 25 columns of random noise named <code>noise_01</code> to <code>noise_25</code>, so you know which features should be dropped.")],
    overview="A good feature-selection method keeps the informative columns and throws away the junk. Because we planted 25 pure-noise columns, "
             "you can grade each method yourself: how many real features did it keep, and how many noise features did it let through?",
    objectives=[
        "Apply filter methods (correlation, univariate F-test, mutual information).",
        "Apply wrapper methods (RFE with cross-validation, sequential selection).",
        "Apply embedded methods (Lasso, tree importance, permutation importance).",
        "Avoid selection leakage and weigh accuracy against model size and runtime.",
    ],
    setup_code='''import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, cross_val_score, KFold
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.feature_selection import SelectKBest, f_regression, mutual_info_regression, RFECV, SequentialFeatureSelector
from sklearn.linear_model import LinearRegression, LassoCV
from sklearn.ensemble import RandomForestRegressor
from sklearn.inspection import permutation_importance

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "housing_sample_dataset.csv")
df = pd.get_dummies(df, columns=["neighborhood"], drop_first=True, dtype=float)

rng = np.random.default_rng(604)
for i in range(1, 26):
    df[f"noise_{i:02d}"] = rng.normal(size=len(df))      # pure noise, unrelated to price

y = df.pop("price_usd")
X = df.fillna(df.median())
real = [c for c in X.columns if not c.startswith("noise_")]
print(X.shape, "->", len(real), "real features +", X.shape[1] - len(real), "noise features")''',
    tasks=[
        dict(title="Baseline and the leakage trap", points=15,
             text="Start with all features, then see how selection can fool you.",
             items=["Split 80/20 (<code>random_state=42</code>). Report the 5-fold CV R&sup2; of linear regression with all features on the training set.",
                    "Select the top 10 features with <code>SelectKBest(f_regression)</code> on the full training set, then cross-validate. Repeat with the selector inside a pipeline. Report both."],
             code='''X_train, X_test, y_train, y_test = None, None, None, None  # TODO

# 1.1 All features
# TODO

# 1.2 Selection outside vs inside cross-validation
# TODO''',
             questions=["Here the two numbers may be close. Explain when selection outside cross-validation becomes seriously misleading (hint: many features, few rows)."]),
        dict(title="Filter methods", points=20,
             text="Rank features without training the final model.",
             items=["Compute the absolute correlation of every feature with price, and list the top 10.",
                    "Compute F-test scores and mutual information, and show the top 10 for each.",
                    "For k = 5, 10, 15 and 20, select by F-test inside a pipeline and report CV R&sup2; and how many noise features got in."],
             code='''# 2.1 Correlation ranking
# TODO

# 2.2 F-test and mutual information
# TODO

# 2.3 k = 5, 10, 15, 20
def count_noise(cols):
    return sum(c.startswith("noise_") for c in cols)
# TODO''',
             questions=["Which real feature did the filter methods undervalue, and why might a univariate method miss it?"]),
        dict(title="Wrapper methods", points=20,
             text="Let a model search for the best subset.",
             items=["Run <code>RFECV</code> with linear regression on scaled features. Plot CV score against number of features and list the features kept.",
                    "Run forward <code>SequentialFeatureSelector</code> to choose 8 features. Report the features and the time it took."],
             code='''# 3.1 RFECV
# TODO

# 3.2 Forward selection of 8 features (time it)
t0 = time.time()
# TODO
print(f"took {time.time() - t0:.1f} s")'''),
        dict(title="Embedded methods", points=25,
             text="Selection that happens while the model trains.",
             items=["Fit <code>LassoCV</code> on scaled features. Report the chosen alpha, the number of non-zero coefficients, and how many of them are noise.",
                    "Fit a random forest and show the top 15 features by impurity importance.",
                    "Compute permutation importance on the test set and compare the two importance rankings.",
                    "Make one table: method, number of features kept, real kept, noise kept, CV R&sup2;."],
             code='''# 4.1 LassoCV
# TODO

# 4.2 Random forest impurity importance
# TODO

# 4.3 Permutation importance on the test set
# TODO

# 4.4 Summary table of all methods (Tasks 2 to 4)
# TODO''',
             questions=["Did any noise feature rank highly by impurity importance but not by permutation importance? Explain why that can happen."]),
        dict(title="Recommend a feature set", points=20,
             text="Decide what goes into production.",
             items=["Choose a final feature set. Fit linear regression on it and evaluate once on the test set.",
                    "Compare test R&sup2;, number of features and training time with the all-feature model."],
             code='''final_features = []  # TODO

# 5.1 Test-set evaluation of the final set
# TODO

# 5.2 Compare with all features
# TODO''',
             questions=["Write a recommendation (100 to 150 words): which features to keep and why, and what you gain and risk by dropping the rest."]),
    ],
    deliverables=[
        "Your completed <code>Module08B_Assignment.ipynb</code>, run from top to bottom with all outputs showing.",
        "The method comparison table (Task 4.4) and the recommendation.",
        "Labeled plots: RFECV curve and importance charts.",
    ],
    rubric=[
        ("1. Baseline and leakage", 15, "Correct baseline; both selection setups run correctly; clear explanation of when leakage matters."),
        ("2. Filter methods", 20, "Correct rankings and k-sweep with noise counts; insightful answer."),
        ("3. Wrapper methods", 20, "RFECV plotted and interpreted; forward selection run and timed."),
        ("4. Embedded methods", 25, "Correct Lasso, impurity and permutation results; complete comparison table; correct explanation."),
        ("5. Recommendation", 20, "One honest test evaluation; sensible trade-off between accuracy, size and runtime."),
    ],
)
