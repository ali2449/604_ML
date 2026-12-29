# title: 5. PyTorch linear regression (read here, run in Colab)
# PyTorch does not run in the browser. Edit this code here, then copy it into the
# Module 12B Colab notebook (link at the top of the page) to run it.
import torch
import torch.nn as nn

torch.manual_seed(0)
X = torch.rand(200, 1) * 10
y = 3 * X + 4 + torch.randn(200, 1) * 2

model = nn.Linear(1, 1)
loss_fn = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)

for epoch in range(500):
    optimizer.zero_grad()
    loss = loss_fn(model(X), y)
    loss.backward()
    optimizer.step()

print(f"w = {model.weight.item():.3f}, b = {model.bias.item():.3f}, loss = {loss.item():.3f}")
