SPEC = dict(
    num=13,
    part="B",
    file="NLP2.html",
    nb_name="Module13B_Assignment.ipynb",
    title="Sentiment Classification, Topics and Word Meaning",
    points=100,
    est_time="5 to 6 hours",
    datasets=[("movie_reviews.csv",
               "2,000 movie reviews (Pang and Lee polarity data), balanced between positive and negative.")],
    overview="You will build and tune a sentiment classifier, find out why it makes the mistakes it makes, "
             "discover what reviewers write about with topic models, and learn word vectors from co-occurrence.",
    objectives=[
        "Build text classification pipelines with Naive Bayes, logistic regression and linear SVM.",
        "Tune vectorizer and model hyperparameters together without leakage.",
        "Interpret a linear text model through its weights and a structured error analysis.",
        "Apply LDA and NMF topic models and LSA word vectors, and judge their quality.",
    ],
    setup_code='''import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV, StratifiedKFold
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.decomposition import LatentDirichletAllocation, NMF, TruncatedSVD
from sklearn.preprocessing import normalize
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
reviews = pd.read_csv(BASE_URL + "movie_reviews.csv")
X_train, X_test, y_train, y_test = train_test_split(
    reviews["review"], reviews["sentiment"], test_size=0.25, stratify=reviews["sentiment"], random_state=42)
print(len(X_train), "training reviews,", len(X_test), "test reviews")''',
    tasks=[
        dict(title="Naive Bayes by hand", points=15,
             text="Understand the simplest text classifier.",
             items=["On the tiny corpus in the starter cell, compute the class priors and the Laplace-smoothed word probabilities by hand (with NumPy), then the predicted class for the test sentence.",
                    "Check your answer with <code>MultinomialNB</code>."],
             code='''tiny_docs = ["great acting great plot", "boring plot", "great fun", "boring boring acting"]
tiny_labels = ["pos", "neg", "pos", "neg"]
test_sentence = "great boring plot"

# 1.1 Priors, smoothed likelihoods, posterior (work in log space)
# TODO

# 1.2 Check with MultinomialNB
# TODO''',
             questions=["What does the \"naive\" assumption ignore, and why does the classifier still work reasonably well on text?"]),
        dict(title="Compare classifiers", points=20,
             text="Use 5-fold stratified cross-validation on the training set.",
             items=["Naive Bayes on counts, logistic regression on TF-IDF and linear SVM on TF-IDF, each as a Pipeline.",
                    "For each, try unigrams and unigrams + bigrams. Report mean accuracy and F1 in one table.",
                    "Report the training time of each pipeline."],
             code='''cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

# 2.1 to 2.3 comparison table with accuracy, F1 and time
# TODO'''),
        dict(title="Tune, test and explain", points=25,
             text="Pick the best family from Task 2 and tune it properly.",
             items=["Grid-search at least three hyperparameters (for example <code>ngram_range</code>, <code>min_df</code>, <code>sublinear_tf</code>, <code>C</code>).",
                    "Evaluate the best pipeline once on the test set: accuracy, classification report and confusion matrix.",
                    "List the 20 most positive and 20 most negative features by model weight.",
                    "Test the model on five sentences you write, including negation (\"not good\") and sarcasm."],
             code='''# 3.1 Grid search
# TODO

# 3.2 Test-set evaluation
# TODO

# 3.3 Top weighted features
# TODO

# 3.4 Your own sentences
my_sentences = []  # TODO''',
             questions=["Did the model handle negation and sarcasm? Explain its behavior using the features it relies on."]),
        dict(title="Error analysis", points=15,
             text="Read the mistakes.",
             items=["Collect all misclassified test reviews with the model's confidence.",
                    "Read at least eight of them (four of each kind) and sort them into categories you define (for example: mixed opinion, plot summary heavy, sarcasm, comparison to other films).",
                    "Count errors per category in a table."],
             code='''# 4.1 Misclassified reviews with confidence
# TODO

# 4.2 / 4.3 Your categories and counts
# TODO''',
             questions=["Which error category would be hardest to fix with a bag-of-words model, and what kind of model might fix it?"]),
        dict(title="Topics and word vectors", points=25,
             text="Unsupervised views of the same text.",
             items=["Fit LDA (on counts) and NMF (on TF-IDF) with 5, 8 and 12 topics. Show the top 10 words per topic for your preferred setting.",
                    "Label each topic with a short name, and show what share of positive and negative reviews belong mostly to each topic.",
                    "Build LSA word vectors with <code>TruncatedSVD</code> (100 dimensions) and show the 8 nearest neighbors of five words of your choice."],
             code='''# 5.1 LDA and NMF
# TODO

# 5.2 Topic names and sentiment mix
# TODO

# 5.3 LSA nearest neighbors
# TODO''',
             questions=["Which topic model gave more interpretable topics here, and how did you decide? What do the LSA neighbors capture well, and where do they go wrong?"]),
    ],
    deliverables=[
        "Your completed <code>Module13B_Assignment.ipynb</code>, run from top to bottom with all outputs showing.",
        "The comparison table, test results, error-category table and topic labels.",
        "All written answers in the <b>Your answer</b> cells.",
    ],
    rubric=[
        ("1. Naive Bayes by hand", 15, "Correct hand computation matching scikit-learn; clear explanation of the assumption."),
        ("2. Compare classifiers", 20, "Fair CV comparison with n-grams, metrics and times."),
        ("3. Tune and explain", 25, "Sensible grid, single honest test evaluation, interpretable weights, thoughtful sentence tests."),
        ("4. Error analysis", 15, "Real reading of errors, clear categories and counts, insightful answer."),
        ("5. Topics and vectors", 25, "Both topic models compared, labeled topics with sentiment mix, LSA neighbors, critical evaluation."),
    ],
)
