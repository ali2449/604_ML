# title: 6. Corpus statistics: vocabulary, Zipf's law, distinctive words
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.feature_extraction.text import CountVectorizer

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
reviews = pd.read_csv(BASE_URL + "movie_reviews.csv")
cv = CountVectorizer()
X = cv.fit_transform(reviews["review"])
freq = np.asarray(X.sum(axis=0)).ravel()
vocab = cv.get_feature_names_out()
order = freq.argsort()[::-1]
print(f"{len(vocab):,} distinct words, {freq.sum():,} tokens")
print("Most common:", list(vocab[order[:12]]))

plt.loglog(np.arange(1, len(freq) + 1), freq[order])
plt.xlabel("rank"); plt.ylabel("frequency"); plt.title("Zipf's law: a straight line on log-log axes"); plt.show()

pos = np.asarray(X[(reviews.sentiment == "positive").values].sum(axis=0)).ravel() + 1
neg = np.asarray(X[(reviews.sentiment == "negative").values].sum(axis=0)).ravel() + 1
ratio = np.log(pos / pos.sum()) - np.log(neg / neg.sum())
mask = (pos + neg) > 50
print("\nMost positive-leaning words:", list(vocab[mask][ratio[mask].argsort()[::-1][:10]]))
print("Most negative-leaning words:", list(vocab[mask][ratio[mask].argsort()[:10]]))
print("\nNames of specific films and actors lead the lists: they appear in few reviews, so raise the threshold or use min_df to focus on general words.")
