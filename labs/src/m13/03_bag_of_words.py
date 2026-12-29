# title: 3. Bag of words and n-grams
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer

docs = ["the movie was good",
        "the movie was not good",
        "good acting, bad plot",
        "bad movie, not good at all"]

cv = CountVectorizer()
X = cv.fit_transform(docs)
print("Vocabulary:", list(cv.get_feature_names_out()))
print(pd.DataFrame(X.toarray(), columns=cv.get_feature_names_out()))

cv2 = CountVectorizer(ngram_range=(1, 2))
cv2.fit(docs)
bigrams = [t for t in cv2.get_feature_names_out() if " " in t]
print("\nBigrams capture word order:", bigrams)
print("Matrix shape with unigrams + bigrams:", cv2.transform(docs).shape)
