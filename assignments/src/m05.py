SPEC = dict(
    num=5,
    file="Module5.html",
    nb_name="Module05_Assignment.ipynb",
    title="Predict House Prices: From Linear Models to Ensembles",
    points=100,
    est_time="5 to 6 hours",
    datasets=[("housing_sample_dataset.csv",
               "1,000 home sales with 12 features (size, rooms, age, garage, lot, distance, school rating, pool, renovation, energy score, neighborhood). Target: <code>price_usd</code>.")],
    overview="You are building a price-estimate tool for a real-estate firm. You will compare linear, polynomial, regularized, tree and ensemble "
             "regressors under one fair evaluation protocol, pick a final model, and explain its errors in business terms.",
    objectives=[
        "Set up a fair comparison: one train/test split, cross-validation on the training set only, and a baseline.",
        "Fit and interpret linear, polynomial and regularized (Ridge, Lasso) regression.",
        "Tune decision trees, random forests and gradient boosting.",
        "Evaluate with MAE, RMSE and R&sup2;, analyze residuals, and justify a final model.",
    ],
    setup_code='''import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, cross_validate, GridSearchCV
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder, PolynomialFeatures
from sklearn.linear_model import LinearRegression, Ridge, Lasso, RidgeCV, LassoCV
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, HistGradientBoostingRegressor
from sklearn.dummy import DummyRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "housing_sample_dataset.csv")
print(df.shape)
df.head()''',
    tasks=[
        dict(title="Set up a fair experiment", points=15,
             text="Prepare data and an evaluation protocol that every later model will share.",
             items=["Split 80/20 with <code>random_state=42</code>. The test set is touched only once, in Task 5.",
                    "Build a <code>ColumnTransformer</code> that imputes and scales numeric features and one-hot encodes <code>neighborhood</code>.",
                    "Write a helper <code>evaluate(model)</code> that returns 5-fold CV MAE, RMSE and R&sup2; on the training set.",
                    "Evaluate a <code>DummyRegressor</code> (predicts the mean) as the baseline."],
             code='''target = "price_usd"
features = [c for c in df.columns if c != target]
numeric = [c for c in features if c != "neighborhood"]
categorical = ["neighborhood"]

# 1.1 Train/test split
X_train, X_test, y_train, y_test = None, None, None, None  # TODO

# 1.2 Preprocessing
prep = None  # TODO

# 1.3 Evaluation helper
def evaluate(model):
    """Return a dict with CV MAE, RMSE and R^2 for Pipeline([('prep', prep), ('model', model)])."""
    # TODO: cross_validate(..., scoring=["neg_mean_absolute_error", "neg_root_mean_squared_error", "r2"])
    return None

# 1.4 Baseline
# TODO: print(evaluate(DummyRegressor()))'''),
        dict(title="Linear and polynomial regression", points=20,
             text="Start simple.",
             items=["Evaluate linear regression with all features.",
                    "Report the five coefficients with the largest absolute value and interpret two of them in dollars.",
                    "Add <code>PolynomialFeatures</code> of degree 2 and 3 (after scaling) and evaluate both. Report how the number of features grows."],
             code='''# 2.1 Linear regression
# TODO

# 2.2 Largest coefficients
# TODO

# 2.3 Polynomial degree 2 and 3
# TODO''',
             questions=["Did the polynomial models help or hurt? Use the train-versus-CV gap to explain why."]),
        dict(title="Regularization", points=20,
             text="Control complexity with Ridge and Lasso.",
             items=["Tune <code>alpha</code> for Ridge and Lasso with cross-validation (for example <code>RidgeCV</code>/<code>LassoCV</code> or <code>GridSearchCV</code>) on the degree-2 polynomial features.",
                    "Report the best alpha and CV scores for each.",
                    "Count how many coefficients Lasso set to exactly zero and list five features it kept."],
             code='''# 3.1 Ridge and Lasso with tuned alpha
# TODO

# 3.2 Best alpha and CV scores
# TODO

# 3.3 Zero coefficients in Lasso
# TODO''',
             questions=["When would you prefer Lasso over Ridge for this business problem?"]),
        dict(title="Trees and ensembles", points=25,
             text="Try non-linear models.",
             items=["Tune a <code>DecisionTreeRegressor</code> over <code>max_depth</code> and <code>min_samples_leaf</code> with <code>GridSearchCV</code>.",
                    "Tune a <code>RandomForestRegressor</code> over at least two hyperparameters.",
                    "Tune <code>HistGradientBoostingRegressor</code> over learning rate and depth (or max leaf nodes). Optional: compare with <code>XGBRegressor</code>.",
                    "Show a feature-importance chart for your best ensemble."],
             code='''# 4.1 Decision tree grid search
# TODO

# 4.2 Random forest grid search
# TODO

# 4.3 Gradient boosting grid search
# TODO

# 4.4 Feature importance chart
# TODO''',
             questions=["Which hyperparameter mattered most for each model, and why?"]),
        dict(title="Choose, test and explain", points=20,
             text="Bring it together.",
             items=["Make one comparison table of every model's CV MAE, RMSE and R&sup2; (including the baseline), sorted by MAE.",
                    "Pick a final model, refit it on the full training set and evaluate it once on the test set.",
                    "Plot residuals against predicted price and report the median absolute error by neighborhood.",
                    "Find the three worst predictions and describe what makes those homes hard to price."],
             code='''# 5.1 Comparison table
# TODO

# 5.2 Final model on the test set
# TODO

# 5.3 Residual plot and error by neighborhood
# TODO

# 5.4 Three worst predictions
# TODO''',
             questions=["Write a short note (150 to 200 words) to the real-estate firm: which model, how accurate in dollars, where it is less reliable, and one way to improve it."]),
    ],
    deliverables=[
        "Your completed <code>Module05_Assignment.ipynb</code>, run from top to bottom with all outputs showing.",
        "The model comparison table and the note to the firm.",
        "Labeled charts: polynomial comparison (optional), feature importance, residuals.",
    ],
    rubric=[
        ("1. Fair experiment", 15, "Correct split, leak-free preprocessing, reusable evaluation helper, baseline reported."),
        ("2. Linear and polynomial", 20, "Correct models and metrics; coefficients interpreted in dollars; overfitting explained with evidence."),
        ("3. Regularization", 20, "Alphas tuned by CV; Lasso sparsity reported; sound comparison."),
        ("4. Trees and ensembles", 25, "Three tuned models with sensible grids; importance chart; insight into hyperparameters."),
        ("5. Choose and explain", 20, "Complete table, single honest test evaluation, residual analysis, clear business note."),
    ],
)
