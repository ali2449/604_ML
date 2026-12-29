# title: 6. PyTorch neural network classifier (read here, run in Colab)
# PyTorch does not run in the browser. Copy this into Colab to run it.
import pandas as pd
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "breast_cancer_wisconsin.csv")
X = df.drop(columns=["id", "diagnosis"]).values
y = (df["diagnosis"] == "Malignant").astype("float32").values
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)
sc = StandardScaler().fit(X_tr)
to_t = lambda a: torch.tensor(a, dtype=torch.float32)
train_dl = DataLoader(TensorDataset(to_t(sc.transform(X_tr)), to_t(y_tr).unsqueeze(1)), batch_size=32, shuffle=True)

model = nn.Sequential(nn.Linear(30, 16), nn.ReLU(), nn.Dropout(0.2), nn.Linear(16, 1))
loss_fn = nn.BCEWithLogitsLoss()
opt = torch.optim.Adam(model.parameters(), lr=1e-3)

for epoch in range(50):
    model.train()
    for xb, yb in train_dl:
        opt.zero_grad()
        loss = loss_fn(model(xb), yb)
        loss.backward()
        opt.step()

model.eval()
with torch.no_grad():
    pred = (torch.sigmoid(model(to_t(sc.transform(X_te)))) > 0.5).float().squeeze()
print("test accuracy:", (pred == to_t(y_te)).float().mean().item())
