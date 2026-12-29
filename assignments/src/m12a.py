SPEC = dict(
    num=12,
    part="A",
    file="Module10.html",
    nb_name="Module12A_Assignment.ipynb",
    title="Build a Neural Network from Scratch",
    points=100,
    est_time="5 to 6 hours",
    datasets=[("make_moons and the breast cancer data",
               "Task 1 to 4 use the two-moons data generated in the setup cell. Task 5 uses <code>breast_cancer_wisconsin.csv</code> from the course repository.")],
    overview="You will write a small neural network with NumPy: the forward pass, the loss, backpropagation and gradient descent. "
             "Then you will check your gradients, study how hidden units, learning rate and activation change what the network learns, and compare it with scikit-learn's MLP.",
    objectives=[
        "Explain a neuron as logistic regression and a network as layers of them.",
        "Implement the forward pass, binary cross-entropy and backpropagation for a one-hidden-layer network.",
        "Verify gradients numerically and train with gradient descent.",
        "Study the effect of architecture and hyperparameters, and use scikit-learn's MLPClassifier correctly.",
    ],
    setup_code='''import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier

X, y = make_moons(n_samples=600, noise=0.25, random_state=604)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
print(X_train.shape, X_test.shape)

def plot_boundary(predict_proba, X, y, ax=None, title=""):
    """Helper: draw the decision surface of any function that maps an (n, 2) array to probabilities."""
    ax = ax or plt.gca()
    xx, yy = np.meshgrid(np.linspace(X[:, 0].min() - .5, X[:, 0].max() + .5, 200),
                         np.linspace(X[:, 1].min() - .5, X[:, 1].max() + .5, 200))
    Z = predict_proba(np.c_[xx.ravel(), yy.ravel()]).reshape(xx.shape)
    ax.contourf(xx, yy, Z, levels=20, cmap="coolwarm", alpha=0.6)
    ax.scatter(X[:, 0], X[:, 1], c=y, cmap="coolwarm", s=10, edgecolor="k", lw=0.2)
    ax.set_title(title)''',
    tasks=[
        dict(title="Forward pass and loss", points=20,
             text="Write the building blocks.",
             items=["Implement <code>sigmoid</code>, <code>tanh</code> (you may use <code>np.tanh</code>), <code>relu</code> and their derivatives.",
                    "Write <code>init_params(n_in, n_hidden, seed)</code> with small random weights and zero biases.",
                    "Write <code>forward(X, params, activation)</code> that returns the output probabilities and a cache of intermediate values.",
                    "Write <code>bce_loss(y, p)</code>. Check: with all weights zero the loss must equal ln(2) &asymp; 0.693."],
             code='''def sigmoid(z):
    return None  # TODO

def relu(z):
    return None  # TODO

def init_params(n_in, n_hidden, seed=0):
    rng = np.random.default_rng(seed)
    # TODO: W1 (n_in x n_hidden), b1, W2 (n_hidden x 1), b2
    return {}

def forward(X, params, activation="tanh"):
    # TODO: Z1 = X @ W1 + b1, H = act(Z1), Z2 = H @ W2 + b2, P = sigmoid(Z2)
    cache = {}
    P = None
    return P, cache

def bce_loss(y, p):
    # TODO: mean binary cross-entropy (clip p to avoid log(0))
    return None''',
             questions=["Why does a zero-weight network give a loss of exactly ln(2)?"]),
        dict(title="Backpropagation and gradient check", points=25,
             text="The heart of the assignment.",
             items=["Write <code>backward(X, y, params, cache, activation)</code> that returns the gradients of the loss for W1, b1, W2 and b2.",
                    "Write a numerical gradient check (central differences) and show that the relative error for every parameter is below 1e-6.",
                    "Derive dL/dZ2 = P &minus; y for sigmoid + cross-entropy in a markdown cell (a few lines of algebra)."],
             code='''def backward(X, y, params, cache, activation="tanh"):
    # TODO: dZ2 = (P - y) / n, dW2 = H.T @ dZ2, ..., dZ1 = (dZ2 @ W2.T) * act'(Z1), dW1 = X.T @ dZ1
    return {}

def gradient_check(X, y, params, activation="tanh", eps=1e-5):
    """Return the relative error between backprop and numerical gradients for each parameter."""
    # TODO
    return {}''',
             questions=["Show your derivation of dL/dZ2 = P &minus; y."]),
        dict(title="Train and visualize", points=20,
             text="Put it together.",
             items=["Write <code>train(X, y, n_hidden, lr, epochs, activation)</code> using full-batch gradient descent. Record training loss and accuracy every epoch.",
                    "Train with 8 hidden units (tanh). Plot the loss curve and the decision boundary on the test set, and report test accuracy.",
                    "Compare with logistic regression's decision boundary and accuracy."],
             code='''def train(X, y, n_hidden=8, lr=1.0, epochs=3000, activation="tanh", seed=0):
    params = init_params(X.shape[1], n_hidden, seed)
    history = []
    # TODO: loop: forward, loss, backward, update
    return params, history

# TODO: train, plot loss and boundary, compare with LogisticRegression'''),
        dict(title="Experiments", points=20,
             text="Change one thing at a time and record test accuracy.",
             items=["Hidden units: 1, 2, 3, 8, 32. Show the five decision boundaries in one figure.",
                    "Learning rate: 0.01, 0.1, 1, 5. Plot the four loss curves.",
                    "Activation: sigmoid, tanh, ReLU with 8 hidden units. Compare loss curves and accuracy."],
             code='''# 4.1 Hidden units
# TODO

# 4.2 Learning rates
# TODO

# 4.3 Activations
# TODO''',
             questions=["What is the smallest hidden layer that solves the moons well, and why can't 1 hidden unit do it?",
                        "What happened with the largest learning rate?"]),
        dict(title="scikit-learn on real data", points=15,
             text="Use <code>MLPClassifier</code> on the breast cancer data.",
             items=["Load the data (1 = malignant), split 75/25 stratified with <code>random_state=42</code>.",
                    "Compare an MLP without scaling, with scaling, and with scaling plus <code>early_stopping=True</code>.",
                    "Compare the best MLP with logistic regression on accuracy and recall, and report training time."],
             code='''BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
cancer = pd.read_csv(BASE_URL + "breast_cancer_wisconsin.csv")
Xc = cancer.drop(columns=["id", "diagnosis"])
yc = (cancer["diagnosis"] == "Malignant").astype(int)

# TODO: split, three MLP variants, logistic regression, timing''',
             questions=["For this tabular dataset, is the neural network worth its extra complexity? Justify with your numbers."]),
    ],
    deliverables=[
        "Your completed <code>Module12A_Assignment.ipynb</code>, run from top to bottom with all outputs showing.",
        "Gradient-check output showing relative errors below 1e-6.",
        "Labeled figures: loss curves, decision boundaries, experiment comparisons.",
    ],
    rubric=[
        ("1. Forward pass and loss", 20, "Correct functions; zero-weight check passes; correct explanation."),
        ("2. Backpropagation", 25, "Correct gradients that pass the numerical check; clear derivation."),
        ("3. Train and visualize", 20, "Working training loop, loss curve, boundary, fair comparison with logistic regression."),
        ("4. Experiments", 20, "All three experiments run and plotted; correct interpretation."),
        ("5. scikit-learn", 15, "Correct comparisons including scaling and early stopping; evidence-based conclusion."),
    ],
)
