# title: 1. Tokenization and normalization
import re
from collections import Counter

text = "I didn't LOVE it... but the acting (by Ana & Ben) was GREAT!!! 10/10, would watch again :)"

print("split():      ", text.split())
tokens = re.findall(r"[a-z0-9']+", text.lower())          # lowercase, keep letters/digits/apostrophes
print("regex tokens: ", tokens)

# Expand a few contractions so "didn't" keeps its negation as a separate word
contractions = {"didn't": "did not", "isn't": "is not", "won't": "will not", "can't": "can not"}
normalized = " ".join(contractions.get(t, t) for t in tokens).split()
print("normalized:   ", normalized)
print("token counts: ", Counter(normalized).most_common(5))
