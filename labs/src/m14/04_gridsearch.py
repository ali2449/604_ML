# title: 4. Tune the whole text pipeline with GridSearchCV
# Heads-up: this sample trains several models, so it can take up to a minute in the browser.
import pandas as pd
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
reviews = pd.read_csv(BASE_URL + "movie_reviews.csv")
X_tr, X_te, y_tr, y_te = train_test_split(reviews["review"], reviews["sentiment"], test_size=0.25,
                                          stratify=reviews["sentiment"], random_state=42)

pipe = Pipeline([("tfidf", TfidfVectorizer(sublinear_tf=True, min_df=2)), ("svm", LinearSVC())])
grid = {"tfidf__ngram_range": [(1, 1), (1, 2)], "svm__C": [0.1, 1.0]}
search = GridSearchCV(pipe, grid, cv=3, scoring="f1_macro", n_jobs=1).fit(X_tr, y_tr)

print("Best settings:", search.best_params_)
print(f"Best CV F1: {search.best_score_:.3f}")
print(f"Test accuracy: {search.score(X_te, y_te):.3f}")
