SPEC = dict(
    num=10,
    part="B",
    file="Module9.html",
    nb_name="Module10B_Assignment.ipynb",
    title="Compress, Visualize and Classify Handwritten Digits",
    points=100,
    est_time="4 to 5 hours",
    datasets=[("scikit-learn's built-in digits dataset",
               "1,797 grayscale images of handwritten digits, 8 &times; 8 pixels each (64 features), loaded with <code>load_digits()</code>. No download needed.")],
    overview="Each digit image is a point in 64-dimensional space. You will measure how much of that space is really needed, "
             "compress and rebuild images, make 2-D maps of the digits, and test whether reduced features keep classification accuracy.",
    objectives=[
        "Explain the curse of dimensionality and compute PCA from the covariance matrix.",
        "Choose the number of components with explained variance and with downstream accuracy.",
        "Compare linear (PCA) and non-linear (t-SNE, kernel PCA) methods for visualization.",
        "Distinguish feature selection from feature extraction and judge the trade-offs.",
    ],
    setup_code='''import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA, KernelPCA
from sklearn.manifold import TSNE
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.feature_selection import SelectKBest, f_classif

digits = load_digits()
X, y = digits.data, digits.target
print(X.shape, "pixel values 0 to 16")
fig, ax = plt.subplots(1, 10, figsize=(10, 1.3))
for i in range(10):
    ax[i].imshow(X[i].reshape(8, 8), cmap="gray_r"); ax[i].axis("off"); ax[i].set_title(y[i])
plt.show()''',
    tasks=[
        dict(title="PCA from scratch", points=20,
             text="Implement PCA with NumPy only, then check it.",
             items=["Center the data, compute the 64 &times; 64 covariance matrix and its eigenvalues and eigenvectors.",
                    "Sort them, compute the explained-variance ratio, and project the data onto the first 2 components.",
                    "Verify that your explained-variance ratios match <code>PCA().explained_variance_ratio_</code> and that your projection matches up to sign."],
             code='''# 1.1 Center, covariance, eigen-decomposition
Xc = None      # TODO
cov = None     # TODO
eigvals, eigvecs = None, None  # TODO: np.linalg.eigh(cov), then sort in descending order

# 1.2 Explained variance ratio and 2-D projection
ratio = None   # TODO
Z_manual = None  # TODO

# 1.3 Compare with scikit-learn
# TODO''',
             questions=["What does the first eigenvector represent for these images? Reshape it to 8 &times; 8 and display it to help you answer."]),
        dict(title="How many components?", points=20,
             text="Two ways to decide.",
             items=["Plot cumulative explained variance and report how many components reach 80%, 90% and 95%.",
                    "Reconstruct images from 2, 5, 10, 20 and 40 components and show the same 5 digits at each level, with the reconstruction error.",
                    "Split 75/25 (<code>stratify=y</code>, <code>random_state=42</code>). Plot CV accuracy of <code>PCA + LogisticRegression</code> against the number of components."],
             code='''# 2.1 Cumulative variance
# TODO

# 2.2 Reconstructions
# TODO: pca.inverse_transform(pca.transform(X))

# 2.3 Accuracy vs number of components
X_train, X_test, y_train, y_test = None, None, None, None  # TODO
# TODO''',
             questions=["Do the variance criterion and the accuracy criterion suggest the same number of components? Which would you use and why?"]),
        dict(title="Map the digits in 2-D", points=25,
             text="Compare visualization methods.",
             items=["Make 2-D scatter plots (colored by digit) with PCA, kernel PCA (RBF) and t-SNE. Time each method.",
                    "For t-SNE, try perplexity 5, 30 and 50 and show all three maps.",
                    "Identify two digits that overlap in the PCA map but separate in t-SNE."],
             code='''# 3.1 PCA, kernel PCA, t-SNE (time each)
# TODO

# 3.2 t-SNE perplexity 5, 30, 50
# TODO''',
             questions=["Why should you not use t-SNE's 2-D output as features for a classifier, or read meaning into the distance between t-SNE clusters?"]),
        dict(title="Selection versus extraction", points=20,
             text="Keep pixels or build new features?",
             items=["Select the 20 best pixels with <code>SelectKBest(f_classif)</code> and show which pixels were chosen as an 8 &times; 8 mask.",
                    "Compare test accuracy of logistic regression and KNN on: all 64 pixels, the 20 selected pixels, and 20 PCA components (all inside pipelines).",
                    "Report training time for each."],
             code='''# 4.1 Select 20 pixels and show the mask
# TODO

# 4.2 Compare accuracy: all pixels, 20 selected, 20 PCA components
# TODO

# 4.3 Training time
# TODO''',
             questions=["Which approach would you pick if a client needed to understand which inputs the model uses? Which if they only cared about accuracy and speed?"]),
        dict(title="Reflection", points=15,
             text="Answer in markdown (150 to 250 words in total).",
             questions=["Explain the curse of dimensionality in your own words, using a result from this assignment as evidence.",
                        "Name one real dataset from your field or job where dimensionality reduction would help, and say which method you would try first."]),
    ],
    deliverables=[
        "Your completed <code>Module10B_Assignment.ipynb</code>, run from top to bottom with all outputs showing.",
        "All written answers in the <b>Your answer</b> cells.",
        "Labeled figures: eigenvector image, cumulative variance, reconstructions, 2-D maps, pixel mask.",
    ],
    rubric=[
        ("1. PCA from scratch", 20, "Correct implementation that matches scikit-learn; eigenvector visualized and interpreted."),
        ("2. Number of components", 20, "Correct thresholds, clear reconstructions with errors, accuracy curve, reasoned choice."),
        ("3. 2-D maps", 25, "Three methods compared and timed; perplexity study; correct interpretation and caveats."),
        ("4. Selection vs extraction", 20, "Pixel mask, fair comparison inside pipelines, times, sensible recommendation."),
        ("5. Reflection", 15, "Accurate explanation backed by own results; realistic application."),
    ],
)
