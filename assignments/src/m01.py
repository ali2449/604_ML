SPEC = dict(
    num=1,
    file="Module1.html",
    nb_name="Module01_Assignment.ipynb",
    title="From an AI Idea to Your First Look at Data",
    points=100,
    est_time="3 to 4 hours",
    datasets=[("housing_sample_dataset.csv",
               "1,000 home sales with price, size, rooms, age, neighborhood and a few features that have missing values.")],
    overview="You will frame a real problem as a machine learning task, practice the Python you need for the rest of the course, "
             "explore a housing dataset with pandas, and compare a first model with a simple baseline.",
    objectives=[
        "Translate a business question into an ML problem: target, features, problem type and success metric.",
        "Write small, correct Python functions with lists, dictionaries, loops and conditionals.",
        "Load, inspect and summarize a dataset with pandas, and make a clearly labeled plot.",
        "Explain why a model must beat a baseline on data it has not seen.",
    ],
    setup_code='''import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "housing_sample_dataset.csv")
print(df.shape)
df.head()''',
    tasks=[
        dict(title="Frame an ML problem", points=15,
             text="Choose a decision that an organization you know (an employer, a hospital, a store, a university office) could improve with data. "
                  "Write a short problem framing in the notebook's markdown cell.",
             items=["The decision and who makes it.",
                    "The <b>target</b> (what you predict) and whether this is regression or classification.",
                    "At least five candidate <b>features</b> and where the data would come from.",
                    "A success metric, and the simple baseline your model must beat.",
                    "One risk: bias, privacy, or a way the model could be misused."],
             questions=["Write your problem framing (items 1 to 5 above)."],
             deliverable="A markdown cell of 150 to 300 words."),
        dict(title="Python essentials", points=20,
             text="Complete the three functions in the starter code without using NumPy or pandas. The test lines at the bottom of the cell must print <code>True</code>.",
             items=["<code>describe(values)</code> returns a dictionary with the <code>count</code>, <code>mean</code>, <code>min</code> and <code>max</code> of a list of numbers.",
                    "<code>median(values)</code> returns the median (sort a copy; handle both odd and even lengths).",
                    "<code>count_by(items)</code> returns a dictionary that counts how often each item appears, e.g. <code>count_by(['a','b','a'])</code> gives <code>{'a': 2, 'b': 1}</code>."],
             code='''def describe(values):
    """Return {'count': ..., 'mean': ..., 'min': ..., 'max': ...} for a list of numbers."""
    # TODO: compute with a loop or built-ins such as len(), sum(), min(), max()
    return None


def median(values):
    """Return the median of a list of numbers."""
    # TODO: sort a copy, then pick the middle value (or the mean of the two middle values)
    return None


def count_by(items):
    """Return a dictionary counting how often each item appears."""
    # TODO: loop over items and update a dictionary
    return None


# Tests: each line should print True when your functions are correct
print(describe([4, 8, 6]) == {"count": 3, "mean": 6.0, "min": 4, "max": 8})
print(median([7, 1, 3]) == 3)
print(median([4, 1, 3, 2]) == 2.5)
print(count_by(["Rural", "Suburb", "Rural"]) == {"Rural": 2, "Suburb": 1})''',
             deliverable="The completed cell, with all four tests printing <code>True</code>."),
        dict(title="Explore the housing data with pandas", points=30,
             text="Use pandas on <code>housing_sample_dataset.csv</code>. Print each result with a short label.",
             items=["Report the number of rows and columns, and the data type of each column.",
                    "Count missing values in each column, and the percentage of rows affected for each column that has any.",
                    "Show summary statistics for <code>price_usd</code>, <code>size_sqft</code> and <code>age_years</code>.",
                    "Compute the average and median price by <code>neighborhood</code>, sorted from highest to lowest average.",
                    "Find the three numeric features most strongly correlated with <code>price_usd</code> (by absolute correlation).",
                    "Make one plot that shows a relationship you find interesting, with a title and axis labels."],
             code='''# 3.1 Shape and data types
# TODO

# 3.2 Missing values: count and percent of rows, for columns that have any
# TODO

# 3.3 Summary statistics for price_usd, size_sqft, age_years
# TODO

# 3.4 Average and median price by neighborhood (sorted by average, highest first)
by_neighborhood = None  # TODO
print(by_neighborhood)

# 3.5 Three numeric features most correlated with price_usd (absolute value)
top3 = None  # TODO: df.corr(numeric_only=True) is a good start
print(top3)

# 3.6 One labeled plot
# TODO: plt.scatter(...) or plt.hist(...), then plt.title, plt.xlabel, plt.ylabel, plt.show()''',
             questions=["Which neighborhood is most expensive on average, and is its median price also the highest? What could explain a difference between the mean and the median?",
                        "Describe what your plot shows in two or three sentences."]),
        dict(title="Baseline versus a first model", points=25,
             text="Predict <code>price_usd</code> from <code>size_sqft</code>, <code>bedrooms</code>, <code>bathrooms</code> and <code>age_years</code>.",
             items=["Split the data 80/20 into training and test sets with <code>random_state=42</code>.",
                    "Baseline: predict the <b>training</b> mean price for every test home, and compute its MAE.",
                    "Fit <code>LinearRegression</code> on the training set and compute its test MAE.",
                    "Print both MAE values formatted as dollars, and how much (in percent) the model improves on the baseline."],
             code='''features = ["size_sqft", "bedrooms", "bathrooms", "age_years"]
X = df[features]
y = df["price_usd"]

# 4.1 Train/test split (80/20, random_state=42)
X_train, X_test, y_train, y_test = None, None, None, None  # TODO

# 4.2 Baseline MAE: predict the training mean for every test home
baseline_mae = None  # TODO

# 4.3 Linear regression MAE on the test set
model_mae = None  # TODO

# 4.4 Print both, and the percent improvement
# TODO''',
             questions=["Why do we compute the baseline from the training set only, and why do we judge the model on the test set?",
                        "Is the improvement large enough to be useful to a home buyer? Explain in terms of dollars."]),
        dict(title="Reflection: tools and cloud", points=10,
             text="Answer in a markdown cell (100 to 200 words).",
             questions=["If the dataset in Task 4 grew to 50 million homes updated daily, which parts of your workflow would you move to the cloud, and which cloud services or tools from this module would you use? Name one cost or risk of doing so."]),
    ],
    deliverables=[
        "Your completed <code>Module01_Assignment.ipynb</code>, run from top to bottom with all outputs showing.",
        "Written answers in the <b>Your answer</b> cells, in full sentences.",
        "Every plot with a title and axis labels.",
    ],
    rubric=[
        ("1. Frame an ML problem", 15, "All five items are present, specific and realistic; target and problem type match."),
        ("2. Python essentials", 20, "All four tests print True; code is readable and uses no NumPy or pandas."),
        ("3. Explore the data", 30, "All six results are correct and labeled; the plot is labeled; both questions are answered with evidence from the output."),
        ("4. Baseline versus model", 25, "Correct split, baseline from training data, correct MAE values and improvement; answers show understanding of held-out evaluation."),
        ("5. Reflection", 10, "Names concrete tools or services and a real cost or risk."),
    ],
)
