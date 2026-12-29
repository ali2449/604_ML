# title: 6. The golden rule: select features inside cross-validation
import numpy as np
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import cross_val_score

# Pure noise: 100 samples, 5,000 random features, random labels. True accuracy is 50%.
rng = np.random.default_rng(0)
X = rng.normal(size=(100, 5000))
y = rng.integers(0, 2, 100)

# WRONG: pick the 20 "best" features using all the labels, then cross-validate
X_sel = SelectKBest(f_classif, k=20).fit_transform(X, y)
wrong = cross_val_score(LogisticRegression(max_iter=1000), X_sel, y, cv=5).mean()

# RIGHT: selection happens inside each training fold
pipe = make_pipeline(SelectKBest(f_classif, k=20), LogisticRegression(max_iter=1000))
right = cross_val_score(pipe, X, y, cv=5).mean()

print(f"Selection outside CV: {wrong:.1%}  <- looks impressive, is fake")
print(f"Selection inside CV:  {right:.1%}  <- honest, about a coin flip")
