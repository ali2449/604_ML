# title: 3. What did the model learn? Top word weights and error analysis
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
reviews = pd.read_csv(BASE_URL + "movie_reviews.csv")
X_tr, X_te, y_tr, y_te = train_test_split(reviews["review"], reviews["sentiment"], test_size=0.25,
                                          stratify=reviews["sentiment"], random_state=42)
vec = TfidfVectorizer(min_df=3, sublinear_tf=True, stop_words="english")
clf = LogisticRegression(max_iter=1000).fit(vec.fit_transform(X_tr), y_tr)

words = vec.get_feature_names_out()
w = clf.coef_[0]                                    # positive weight -> "positive" class
print("Most positive words:", list(words[np.argsort(w)[-15:][::-1]]))
print("Most negative words:", list(words[np.argsort(w)[:15]]))

proba = clf.predict_proba(vec.transform(X_te))[:, 1]
wrong = np.where((proba > 0.5) != (y_te.values == "positive"))[0]
print(f"\n{len(wrong)} test errors. The most confident mistake:")
i = wrong[np.argmax(np.abs(proba[wrong] - 0.5))]
print(f"true = {y_te.iloc[i]}, P(positive) = {proba[i]:.2f}\n{X_te.iloc[i][:500]}...")
