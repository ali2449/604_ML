# title: 6. Meaning from co-occurrence: LSA word vectors
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from sklearn.preprocessing import normalize

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
reviews = pd.read_csv(BASE_URL + "movie_reviews.csv")
vec = TfidfVectorizer(min_df=5, stop_words="english", sublinear_tf=True)
X = vec.fit_transform(reviews["review"])               # documents x words

svd = TruncatedSVD(n_components=100, random_state=0).fit(X)
word_vecs = normalize(svd.components_.T)               # each word -> 100-number vector
words = vec.get_feature_names_out()
index = {w: i for i, w in enumerate(words)}

def neighbors(word, k=8):
    sims = word_vecs @ word_vecs[index[word]]
    return [words[j] for j in np.argsort(sims)[::-1][1:k + 1]]

for w in ["funny", "horror", "alien", "boring", "oscar"]:
    print(f"{w:<8} -> {', '.join(neighbors(w))}")
print("\nword2vec (gensim) learns similar vectors with a neural network; gensim does not run in the browser, so use the Colab notebook for it.")
