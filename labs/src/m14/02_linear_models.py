# title: 2. Naive Bayes vs logistic regression vs linear SVM (TF-IDF)
# Heads-up: this sample trains several models, so it can take up to a minute in the browser.
import pandas as pd
from sklearn.model_selection import cross_val_score, StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
reviews = pd.read_csv(BASE_URL + "movie_reviews.csv")
X, y = reviews["review"], reviews["sentiment"]
cv = StratifiedKFold(3, shuffle=True, random_state=0)

models = {
    "Naive Bayes (counts)": make_pipeline(CountVectorizer(min_df=2), MultinomialNB()),
    "Logistic regression (TF-IDF)": make_pipeline(TfidfVectorizer(min_df=2, sublinear_tf=True), LogisticRegression(max_iter=1000)),
    "Linear SVM (TF-IDF, 1-2 grams)": make_pipeline(TfidfVectorizer(min_df=2, ngram_range=(1, 2), sublinear_tf=True), LinearSVC()),
}
for name, m in models.items():
    print(f"{name:<32} 3-fold accuracy {cross_val_score(m, X, y, cv=cv).mean():.3f}")
