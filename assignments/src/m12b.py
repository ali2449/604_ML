SPEC = dict(
    num=12,
    part="B",
    file="PyTorch.html",
    nb_name="Module12B_Assignment.ipynb",
    title="From Linear Regression to a Neural Network in PyTorch",
    points=100,
    est_time="5 to 6 hours (use Colab: PyTorch does not run in the browser)",
    datasets=[("housing_sample_dataset.csv", "1,000 home sales (Tasks 2 and 5: regression on <code>price_usd</code>)."),
              ("breast_cancer_wisconsin.csv", "569 tumors, 30 features (Tasks 3 and 4: classification, 1 = malignant).")],
    overview="You will build the same models three ways in PyTorch: by hand with tensors and autograd, with <code>nn.Module</code>, and as a deeper network with regularization. "
             "Do this assignment in Google Colab; the Python Lab on this page cannot run PyTorch.",
    lab_note="PyTorch does not run in the browser, so the PyTorch samples and the assignment starter show a message when you press Run. "
             "Samples 1 to 4 teach the same ideas (tensors, the training loop, autograd, mini-batches) in NumPy and do run here. "
             "Use the Colab buttons for anything that imports <code>torch</code>.",
    objectives=[
        "Work with tensors, shapes, devices and automatic differentiation.",
        "Write a complete training loop: forward, loss, backward, step, zero_grad.",
        "Use Dataset/DataLoader, nn.Module, optimizers and loss functions correctly.",
        "Train a deeper network with dropout, weight decay and early stopping, and compare it with scikit-learn.",
    ],
    setup_code='''import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

torch.manual_seed(42)
np.random.seed(42)
device = "cuda" if torch.cuda.is_available() else "cpu"
print("PyTorch", torch.__version__, "on", device)

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
housing = pd.read_csv(BASE_URL + "housing_sample_dataset.csv")
cancer = pd.read_csv(BASE_URL + "breast_cancer_wisconsin.csv")''',
    tasks=[
        dict(title="Tensors and autograd", points=15,
             text="Warm up with the core objects.",
             items=["Create tensors for X (5 &times; 3) and w (3 &times; 1); compute X @ w and explain the shapes. Move a tensor to <code>device</code>.",
                    "For f(a, b) = (3a&sup2; + ab) &middot; tanh(b), compute df/da and df/db at a = 1.5, b = &minus;0.5 with autograd, and check them by hand or with finite differences.",
                    "Show what happens to <code>.grad</code> if you call <code>backward()</code> twice without zeroing, and explain why the training loop calls <code>zero_grad()</code>."],
             code='''# 1.1 Tensors and shapes
# TODO

# 1.2 Autograd vs manual/finite-difference gradients
a = torch.tensor(1.5, requires_grad=True)
b = torch.tensor(-0.5, requires_grad=True)
# TODO

# 1.3 Gradient accumulation
# TODO'''),
        dict(title="Linear regression by hand, then with nn.Linear", points=20,
             text="Predict <code>price_usd</code> from <code>size_sqft</code>, <code>bedrooms</code>, <code>bathrooms</code>, <code>age_years</code> and <code>distance_to_downtown_mi</code>.",
             items=["Split 80/20 (<code>random_state=42</code>), standardize X with training statistics, and express y in $1000s.",
                    "Train with raw tensors: w and b with <code>requires_grad=True</code>, MSE loss, manual update inside <code>torch.no_grad()</code>.",
                    "Train the same model with <code>nn.Linear</code>, <code>nn.MSELoss</code> and <code>torch.optim.SGD</code>.",
                    "Check both against scikit-learn's <code>LinearRegression</code> (coefficients and test RMSE)."],
             code='''features = ["size_sqft", "bedrooms", "bathrooms", "age_years", "distance_to_downtown_mi"]

# 2.1 Split, scale, tensors
# TODO

# 2.2 Manual training with autograd
# TODO

# 2.3 nn.Linear + optimizer
# TODO

# 2.4 Compare with scikit-learn
# TODO'''),
        dict(title="Logistic regression with DataLoader", points=20,
             text="Classify tumors (1 = malignant).",
             items=["Split 75/25 stratified, scale, and wrap the training data in a <code>TensorDataset</code> and <code>DataLoader</code> (batch size 32, shuffled).",
                    "Write an <code>nn.Module</code> subclass for logistic regression and train it with <code>nn.BCEWithLogitsLoss</code> and Adam.",
                    "Report test accuracy, precision, recall and the confusion matrix.",
                    "Explain why we use <code>BCEWithLogitsLoss</code> on raw outputs instead of applying sigmoid first."],
             code='''# 3.1 Data and DataLoader
# TODO

class LogisticModel(nn.Module):
    def __init__(self, n_features):
        super().__init__()
        # TODO
    def forward(self, x):
        # TODO: return logits
        return None

# 3.2 Training loop
# TODO

# 3.3 Metrics
# TODO'''),
        dict(title="A deeper network with regularization", points=30,
             text="Same data as Task 3, with a validation set.",
             items=["Split the training data again into train/validation (80/20).",
                    "Build an MLP with two hidden layers (for example 64 and 32 units), ReLU and dropout.",
                    "Train for up to 200 epochs with Adam and weight decay; record train and validation loss every epoch and keep the weights from the best validation epoch (early stopping with patience 15).",
                    "Plot train and validation loss curves, then evaluate the best model once on the test set.",
                    "Run a small experiment: no dropout vs dropout 0.3, and weight decay 0 vs 1e-3. Report validation loss for each."],
             code='''class MLP(nn.Module):
    def __init__(self, n_features, hidden=(64, 32), dropout=0.3):
        super().__init__()
        # TODO: nn.Sequential(...)
    def forward(self, x):
        return None

def fit(model, train_dl, X_val, y_val, epochs=200, lr=1e-3, weight_decay=1e-3, patience=15):
    """Train with early stopping; return the model with the best validation weights and the loss history."""
    # TODO
    return model, {"train": [], "val": []}

# TODO: train, plot curves, test once, run the dropout / weight-decay experiment''',
             questions=["What do your loss curves show about overfitting, and how did dropout and weight decay change them?"]),
        dict(title="Compare and reflect", points=15,
             text="Put the deep model in context.",
             items=["Compare the MLP with scikit-learn's <code>LogisticRegression</code> and <code>RandomForestClassifier</code> on the same split (accuracy, recall, training time).",
                    "Optional: train an MLP regressor for house prices and compare with Task 2."],
             code='''# 5.1 Comparison table
# TODO''',
             questions=["When is PyTorch worth using instead of scikit-learn? Answer with reference to your results and to the kinds of data (images, text, very large datasets) where deep learning shines."]),
    ],
    deliverables=[
        "Your completed <code>Module12B_Assignment.ipynb</code> run in Colab from top to bottom, with all outputs showing.",
        "Loss curves for Tasks 2 to 4 and the comparison table.",
        "All written answers in the <b>Your answer</b> cells.",
    ],
    rubric=[
        ("1. Tensors and autograd", 15, "Correct shapes, gradients verified, accumulation explained."),
        ("2. Linear regression", 20, "Manual and nn.Linear versions both match scikit-learn."),
        ("3. Logistic regression", 20, "Correct Dataset/DataLoader, nn.Module, loss and metrics; correct explanation of logits."),
        ("4. Deeper network", 30, "Working early stopping, clear curves, one honest test evaluation, regularization experiment interpreted."),
        ("5. Compare and reflect", 15, "Fair comparison and a thoughtful answer about when deep learning pays off."),
    ],
)
