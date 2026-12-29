# title: 4. TF-IDF by hand, then with scikit-learn
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

docs = ["the cat sat on the mat", "the dog sat on the log", "cats and dogs are pets"]
counts = CountVectorizer().fit(docs)
tf = counts.transform(docs).toarray()
vocab = counts.get_feature_names_out()

n = len(docs)
df_ = (tf > 0).sum(axis=0)
idf = np.log((1 + n) / (1 + df_)) + 1            # scikit-learn's smoothed idf
tfidf = tf * idf
tfidf = tfidf / np.linalg.norm(tfidf, axis=1, keepdims=True)   # L2-normalize each document

sk = TfidfVectorizer().fit_transform(docs).toarray()
print("idf per word:\n", pd.Series(idf, index=vocab).round(3).sort_values())
print("\nHand-computed equals scikit-learn:", np.allclose(tfidf, sk))
print(pd.DataFrame(sk, columns=vocab).round(2))
