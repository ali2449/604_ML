SPEC = dict(
    num=3,
    file="LR.html",
    nb_name="Module03_Assignment.ipynb",
    title="Linear Regression from Scratch",
    points=100,
    est_time="4 to 5 hours",
    datasets=[("housing_sample_dataset.csv",
               "1,000 home sales with price, size, rooms, age, distance to downtown, lot size and neighborhood.")],
    overview="You will build linear regression three ways (the summation formulas, the normal equation and gradient descent), "
             "check each against scikit-learn, and then look for the data problems that make regression results misleading.",
    objectives=[
        "Use vectors, dot products, norms and matrix products correctly, with attention to shapes.",
        "Derive and compute the least-squares slope and intercept by hand.",
        "Solve multiple regression with the normal equation and explain each matrix in it.",
        "Implement gradient descent and explain how the learning rate and feature scaling affect it.",
        "Diagnose residuals, outliers and multicollinearity.",
    ],
    setup_code='''import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "housing_sample_dataset.csv")
print(df.shape)
df.head()''',
    tasks=[
        dict(title="Linear algebra warm-up", points=15,
             text="Use NumPy, and show each result.",
             items=["For <code>a = [2, -1, 3]</code> and <code>b = [4, 0, -2]</code>: compute the dot product, both L2 norms and the cosine similarity. Are they orthogonal?",
                    "Solve the system 2x + y &minus; z = 8, &minus;3x &minus; y + 2z = &minus;11, &minus;2x + y + 2z = &minus;3 with <code>np.linalg.solve</code> and check your answer by multiplying back.",
                    "Create a 1000 &times; 5 matrix <code>X</code> and a length-5 vector <code>w</code>. Predict the shape of <code>X @ w</code>, <code>X.T @ X</code> and <code>X @ X.T</code> before running, then check."],
             code='''a = np.array([2, -1, 3])
b = np.array([4, 0, -2])

# 1.1 Dot product, norms, cosine similarity
# TODO

# 1.2 Solve the 3x3 system and verify A @ solution == rhs
A = None    # TODO
rhs = None  # TODO

# 1.3 Shapes
X = np.random.default_rng(0).normal(size=(1000, 5))
w = np.ones(5)
# TODO: print the three shapes''',
             questions=["Why does <code>X @ X.T</code> become expensive for a large dataset, while <code>X.T @ X</code> stays small?"]),
        dict(title="Simple regression with the formulas", points=20,
             text="Model <code>price_usd</code> as a function of <code>size_sqft</code> only.",
             items=["Compute the slope and intercept with the least-squares formulas, using only NumPy sums and means.",
                    "Check them against <code>np.polyfit</code> and <code>LinearRegression</code>.",
                    "Compute SSE, MSE and R&sup2; yourself.",
                    "Plot the data with your fitted line."],
             code='''x = df["size_sqft"].to_numpy(dtype=float)
y = df["price_usd"].to_numpy(dtype=float)

# 2.1 Slope and intercept from the formulas
b1 = None  # TODO
b0 = None  # TODO

# 2.2 Compare with np.polyfit and LinearRegression
# TODO

# 2.3 SSE, MSE, R^2
# TODO

# 2.4 Scatter plot with the fitted line
# TODO''',
             questions=["Interpret the slope in dollars per square foot. Does the intercept have a sensible meaning here? Why or why not?"]),
        dict(title="Multiple regression with the normal equation", points=25,
             text="Use the features <code>size_sqft</code>, <code>bedrooms</code>, <code>bathrooms</code>, <code>age_years</code> and <code>distance_to_downtown_mi</code>.",
             items=["Build the design matrix <code>X</code> with a column of ones, and the target vector <code>y</code>. Print their shapes.",
                    "Compute &beta; = (X&#7488;X)&#8315;&sup1;X&#7488;y with <code>np.linalg.solve</code> (not <code>inv</code>), and compare with <code>LinearRegression</code>.",
                    "Predict the price of a 1,600 sq ft, 3-bedroom, 2-bathroom, 15-year-old home 6 miles from downtown.",
                    "Report R&sup2; for this model and for the size-only model from Task 2."],
             code='''features = ["size_sqft", "bedrooms", "bathrooms", "age_years", "distance_to_downtown_mi"]

# 3.1 Design matrix and target
X = None  # TODO: np.column_stack([np.ones(len(df)), ...])
y = df["price_usd"].to_numpy(dtype=float)

# 3.2 Normal equation and comparison with scikit-learn
beta = None  # TODO

# 3.3 Prediction for the new home
new_home = None  # TODO: remember the leading 1 for the intercept

# 3.4 R^2 of this model vs the size-only model
# TODO''',
             questions=["Explain in your own words what X&#7488;X and X&#7488;y contain, and why we prefer <code>solve</code> to computing the inverse.",
                        "Raw coefficients are in different units. Multiply each coefficient by its feature's standard deviation: which feature moves the price most for a typical change, and does that match your intuition?"]),
        dict(title="Gradient descent", points=20,
             text="Fit the same five-feature model with gradient descent.",
             items=["Standardize the features (subtract the mean, divide by the standard deviation) and keep <code>y</code> in thousands of dollars.",
                    "Write <code>gradient_descent(X, y, lr, n_iter)</code> that returns the coefficients and the MSE at every step.",
                    "Run it with three learning rates (for example 0.001, 0.01 and 0.1) and plot the three loss curves on one chart.",
                    "Check that your best run matches the normal equation solved on the same standardized data."],
             code='''# 4.1 Standardize features, target in $ thousands
Xs = None  # TODO
ys = df["price_usd"].to_numpy(dtype=float) / 1000

def gradient_descent(X, y, lr=0.01, n_iter=1000):
    """X already includes a column of ones. Returns (beta, history of MSE)."""
    beta = np.zeros(X.shape[1])
    history = []
    for _ in range(n_iter):
        # TODO: predictions, errors, gradient = (2/n) * X.T @ errors, update beta
        pass
    return beta, history

# 4.3 Three learning rates, one plot
# TODO

# 4.4 Compare with the normal equation on Xs
# TODO''',
             questions=["What happened with the largest learning rate, and why does standardizing the features make gradient descent work better?"]),
        dict(title="Diagnose the model", points=20,
             text="Check whether the model from Task 3 can be trusted.",
             items=["Plot residuals against predicted values. Describe any pattern.",
                    "List the five homes with the largest absolute residuals. What do they have in common?",
                    "Refit without those five homes and report how much each coefficient changes.",
                    "Show the correlation matrix of the five features and comment on any pair above 0.7 in absolute value."],
             code='''# 5.1 Residuals vs predicted values
# TODO

# 5.2 Five largest absolute residuals
# TODO

# 5.3 Refit without them and compare coefficients
# TODO

# 5.4 Correlation matrix of the features
# TODO''',
             questions=["Would you report this model to a real-estate client as is? Name the two most important problems you found and how you would address them."]),
    ],
    deliverables=[
        "Your completed <code>Module03_Assignment.ipynb</code>, run from top to bottom with all outputs showing.",
        "Answers in the <b>Your answer</b> cells.",
        "Hand-written formulas implemented in NumPy where a task asks for them (library calls only for checking).",
    ],
    rubric=[
        ("1. Linear algebra warm-up", 15, "Correct values, solution verified, shapes predicted and explained."),
        ("2. Simple regression", 20, "Formulas implemented correctly and match the libraries; correct SSE, MSE, R&sup2;; plot; sound interpretation."),
        ("3. Normal equation", 25, "Correct design matrix, coefficients match scikit-learn, correct prediction and R&sup2; comparison; clear explanation."),
        ("4. Gradient descent", 20, "Working implementation, three labeled loss curves, match with the normal equation, correct explanation."),
        ("5. Diagnostics", 20, "Residual plot, outliers identified and their effect measured, correlation check, a thoughtful recommendation."),
    ],
)
