# title: 5. Search movie reviews with TF-IDF and cosine similarity
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
reviews = pd.read_csv(BASE_URL + "movie_reviews.csv")
vec = TfidfVectorizer(stop_words="english", min_df=3, max_df=0.8, sublinear_tf=True)
X = vec.fit_transform(reviews["review"])
print("Document-term matrix:", X.shape)

query = "funny romantic comedy with a great cast"          # try your own query
scores = cosine_similarity(vec.transform([query]), X).ravel()
top = scores.argsort()[::-1][:5]
for i in top:
    print(f"\n[{scores[i]:.3f}] {reviews.loc[i, 'sentiment']}: {reviews.loc[i, 'review'][:160]}...")
