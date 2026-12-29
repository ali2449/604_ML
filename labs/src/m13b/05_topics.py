# title: 5. Topic modeling: LDA and NMF
# Heads-up: this sample trains several models, so it can take up to a minute in the browser.
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.decomposition import LatentDirichletAllocation, NMF

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
reviews = pd.read_csv(BASE_URL + "movie_reviews.csv")
extra = ["film", "movie", "one", "like", "just", "story", "character", "characters", "time", "good", "even", "make", "way", "really", "does"]
stop = list(ENGLISH_STOP_WORDS.union(extra))

def show(model, words, n=8):
    for k, comp in enumerate(model.components_):
        print(f"  topic {k}: {', '.join(words[np.argsort(comp)[-n:][::-1]])}")

cv = CountVectorizer(max_df=0.5, min_df=10, max_features=2000, stop_words=stop)
counts = cv.fit_transform(reviews["review"])
lda = LatentDirichletAllocation(n_components=6, learning_method="batch", max_iter=10, random_state=0).fit(counts)
print("LDA topics (word counts):"); show(lda, cv.get_feature_names_out())

tf = TfidfVectorizer(max_df=0.5, min_df=10, stop_words=stop)
X = tf.fit_transform(reviews["review"])
nmf = NMF(n_components=6, init="nndsvda", solver="mu", random_state=0, max_iter=400).fit(X)
print("\nNMF topics (TF-IDF):"); show(nmf, tf.get_feature_names_out())
