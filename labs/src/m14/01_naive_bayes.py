# title: 1. Naive Bayes sentiment classifier
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
reviews = pd.read_csv(BASE_URL + "movie_reviews.csv")
X_tr, X_te, y_tr, y_te = train_test_split(reviews["review"], reviews["sentiment"], test_size=0.25,
                                          stratify=reviews["sentiment"], random_state=42)

nb = make_pipeline(CountVectorizer(min_df=2), MultinomialNB(alpha=1.0)).fit(X_tr, y_tr)
print(classification_report(y_te, nb.predict(X_te), digits=3))

for text in ["a moving, beautifully acted film", "a dull, predictable mess", "not as bad as I expected"]:
    p = nb.predict_proba([text])[0]
    print(f"{text!r:42} -> {nb.classes_[p.argmax()]} ({p.max():.2f})")
