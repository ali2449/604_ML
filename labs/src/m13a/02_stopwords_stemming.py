# title: 2. Stopwords and stemming (and the negation trap)
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

sentence = "this movie was not good and the actors were not convincing at all"
tokens = sentence.split()

kept = [t for t in tokens if t not in ENGLISH_STOP_WORDS]
print("Original:          ", tokens)
print("Stopwords removed: ", kept)
print("'not' is in the stop list:", "not" in ENGLISH_STOP_WORDS, "-> 'not good' becomes 'good'!")

# Keep negations by removing them from the stop list
custom = ENGLISH_STOP_WORDS - {"not", "no", "nor"}
print("Custom list:       ", [t for t in tokens if t not in custom])

stem = PorterStemmer()
words = ["running", "runs", "ran", "easily", "fairly", "studies", "studying", "generous", "generation"]
print("\nPorter stems:", {w: stem.stem(w) for w in words})
print("Stems are not always real words, and different words can collide (generous / generation).")
