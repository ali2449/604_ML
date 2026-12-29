SPEC = dict(
    num=13,
    part="A",
    file="NLP1.html",
    nb_name="Module13A_Assignment.ipynb",
    title="Build a Text Preprocessing Pipeline and a Review Search Engine",
    points=100,
    est_time="4 to 5 hours",
    datasets=[("movie_reviews.csv",
               "2,000 movie reviews (Pang and Lee polarity data), 1,000 positive and 1,000 negative, about 750 words each.")],
    overview="Before a model can learn from text, the text must become numbers. You will write your own preprocessing function, "
             "measure what each step does to the vocabulary, implement TF-IDF by hand, and build a small search engine over the reviews.",
    objectives=[
        "Tokenize and normalize text, and handle stopwords and negation deliberately.",
        "Compare stemming with no stemming and judge the trade-off.",
        "Represent documents with bag of words, n-grams and TF-IDF, and compute TF-IDF by hand.",
        "Use cosine similarity to retrieve and compare documents.",
    ],
    setup_code='''import re
from collections import Counter
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
reviews = pd.read_csv(BASE_URL + "movie_reviews.csv")
print(reviews.shape)
reviews.head()''',
    tasks=[
        dict(title="Explore the corpus", points=10,
             text="Know your text.",
             items=["Report review length in words (mean, median, min, max) by sentiment, with a histogram.",
                    "List the 20 most frequent tokens before any cleaning. What do you notice?"],
             code='''# 1.1 Review lengths by sentiment
# TODO

# 1.2 Top 20 raw tokens
# TODO'''),
        dict(title="Your preprocessing function", points=25,
             text="Write <code>preprocess(text, lowercase=True, remove_stop=True, keep_negation=True, stem=False)</code> that returns a list of tokens.",
             items=["Lowercase, strip punctuation and numbers with a regular expression, and expand common contractions (n't &rarr; not).",
                    "Remove English stopwords, but keep negation words when <code>keep_negation=True</code>.",
                    "Optionally apply the Porter stemmer.",
                    "Show the output for three example sentences that contain negation, punctuation and numbers.",
                    "Make a table of vocabulary size and total tokens on the full corpus for at least four settings of the options."],
             code='''stemmer = PorterStemmer()
NEGATIONS = {"not", "no", "nor", "never"}

def preprocess(text, lowercase=True, remove_stop=True, keep_negation=True, stem=False):
    """Return a list of cleaned tokens."""
    # TODO
    return []

examples = ["I didn't like this movie at all!!!",
            "The 2 leads were NOT bad; the script was terrible.",
            "Running, ran, runs: it's a movie about runners."]
for e in examples:
    print(preprocess(e))

# 2.5 Vocabulary size table
# TODO''',
             questions=["Which step shrinks the vocabulary most? Which step could hurt a sentiment model, and why?"]),
        dict(title="Bag of words and n-grams", points=20,
             text="Turn tokens into vectors.",
             items=["Use <code>CountVectorizer(analyzer=preprocess)</code> (or <code>tokenizer=</code>) to build a document-term matrix. Report its shape and sparsity (percent of zeros).",
                    "Repeat with unigrams + bigrams and with <code>min_df=5</code>. Report the shape and sparsity of each.",
                    "List the 15 most frequent bigrams after preprocessing."],
             code='''# 3.1 Unigram matrix, shape and sparsity
# TODO

# 3.2 Unigrams + bigrams, min_df=5
# TODO

# 3.3 Top bigrams
# TODO''',
             questions=["Give two bigrams that carry meaning their single words do not."]),
        dict(title="TF-IDF by hand", points=20,
             text="Prove you understand the formula.",
             items=["On the first 50 reviews, compute TF-IDF yourself with NumPy (scikit-learn's smoothed idf and L2 normalization).",
                    "Check that it matches <code>TfidfVectorizer</code> with the same vocabulary (<code>np.allclose</code>).",
                    "For one review, list its 10 highest-weighted words and explain why they score high."],
             code='''sample = reviews["review"].iloc[:50]

# 4.1 Counts -> tf, df, idf, tf-idf, L2 normalize
# TODO

# 4.2 Compare with TfidfVectorizer
# TODO

# 4.3 Top words of one review
# TODO'''),
        dict(title="A review search engine", points=25,
             text="Use TF-IDF and cosine similarity on all 2,000 reviews.",
             items=["Write <code>search(query, k=5)</code> that returns the k most similar reviews with their scores and sentiment.",
                    "Run it for three queries of your choice and show the results.",
                    "Write <code>more_like_this(i, k=5)</code> that finds the reviews most similar to review i.",
                    "Compare search results with and without stemming for one query, and say which you prefer."],
             code='''# 5.1 Vectorize and search
vec = None  # TODO: TfidfVectorizer(...)
X = None    # TODO

def search(query, k=5):
    # TODO
    return None

def more_like_this(i, k=5):
    # TODO
    return None

# 5.2 Three queries; 5.3 more_like_this; 5.4 stemming comparison
# TODO''',
             questions=["Where does your search engine fail? Give an example query and explain the limitation of word-count methods it exposes."]),
    ],
    deliverables=[
        "Your completed <code>Module13A_Assignment.ipynb</code>, run from top to bottom with all outputs showing.",
        "The vocabulary-size table, the TF-IDF check, and search results for three queries.",
        "All written answers in the <b>Your answer</b> cells.",
    ],
    rubric=[
        ("1. Explore", 10, "Correct length statistics and histogram; sensible observation about raw tokens."),
        ("2. Preprocessing", 25, "Correct, configurable function; negation handled; vocabulary table; good reasoning."),
        ("3. Bag of words", 20, "Correct matrices, sparsity and bigrams; meaningful examples."),
        ("4. TF-IDF by hand", 20, "Hand computation matches scikit-learn; top words explained."),
        ("5. Search engine", 25, "Working search and more-like-this; stemming comparison; honest discussion of limits."),
    ],
)
