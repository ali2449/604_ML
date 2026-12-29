# title: 3. NumPy: fast math on whole arrays
import numpy as np

sizes = np.array([1200, 1850, 2400, 950, 3100])     # square feet
prices = np.array([240, 365, 455, 199, 610]) * 1000  # dollars

# Vectorized math: one line, no loop
price_per_sqft = prices / sizes
print("Price per sq ft:", np.round(price_per_sqft, 1))
print("Mean:", prices.mean(), " Std:", round(prices.std(), 1))

# Boolean masks select rows that meet a condition
big = sizes > 2000
print("Homes over 2,000 sq ft cost:", prices[big])

# A 2-D array is a table: rows = homes, columns = features
X = np.column_stack([sizes, [2, 3, 4, 2, 5]])
print("Shape (rows, columns):", X.shape)
print(X)

# Random numbers with a fixed seed give the same result every run
rng = np.random.default_rng(42)
print("Five random draws:", rng.normal(loc=0, scale=1, size=5).round(3))
