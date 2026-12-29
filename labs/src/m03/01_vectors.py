# title: 1. Vectors: houses as lists of numbers
import numpy as np

# Each house is a vector: [size_sqft, bedrooms, bathrooms, age_years]
h1 = np.array([1200, 3, 2, 10])
h2 = np.array([1800, 4, 3, 5])
h3 = np.array([950, 2, 1, 20])

print("h2 - h1 =", h2 - h1)
print("2 * h1  =", 2 * h1)

# Dot product = weighted sum: a linear model's prediction
w = np.array([150, 30_000, 25_000, -2_000])   # dollars per unit of each feature
bias = 50_000
for name, h in [("h1", h1), ("h2", h2), ("h3", h3)]:
    print(f"prediction {name}: ${w @ h + bias:,.0f}")

# Norms and distances
print("\nL2 norm of h1:", round(np.linalg.norm(h1), 1))
print("Distance h1-h2:", round(np.linalg.norm(h1 - h2), 1))
print("Distance h1-h3:", round(np.linalg.norm(h1 - h3), 1))
print("Size dominates the distance: that is why we scale features before distance-based models.")
