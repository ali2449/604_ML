# title: 3. Naive Bayes, SVM and decision trees side by side
import pandas as pd
from sklearn.model_selection import cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.naive_bayes import GaussianNB
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "breast_cancer_wisconsin.csv")
X = df.drop(columns=["id", "diagnosis"])
y = (df["diagnosis"] == "Malignant").astype(int)

models = {
    "Gaussian Naive Bayes": GaussianNB(),
    "SVM, linear kernel": make_pipeline(StandardScaler(), SVC(kernel="linear")),
    "SVM, RBF kernel": make_pipeline(StandardScaler(), SVC(kernel="rbf", C=1.0, gamma="scale")),
    "Decision tree (depth 4)": DecisionTreeClassifier(max_depth=4, random_state=0),
    "Decision tree (no limit)": DecisionTreeClassifier(random_state=0),
}
for name, m in models.items():
    cv = cross_validate(m, X, y, cv=5, scoring=["accuracy", "recall"], return_train_score=True)
    print(f"{name:<25} train acc {cv['train_accuracy'].mean():.3f}  CV acc {cv['test_accuracy'].mean():.3f}"
          f"  CV recall {cv['test_recall'].mean():.3f}")
print("\nThe unlimited tree memorizes the training data (train accuracy 1.0) but generalizes worse.")
