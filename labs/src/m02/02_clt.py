# title: 2. The Central Limit Theorem, by simulation
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
population = rng.exponential(scale=7, size=100_000)   # a skewed population (like time on site)

fig, axes = plt.subplots(1, 3, figsize=(12, 3.5))
axes[0].hist(population, bins=60, color="gray")
axes[0].set_title("Population (skewed)")

for ax, n in zip(axes[1:], [5, 50]):
    means = [rng.choice(population, size=n).mean() for _ in range(2000)]
    ax.hist(means, bins=40, color="tab:blue")
    ax.set_title(f"2,000 sample means, n = {n}")
    print(f"n={n:>2}: SD of sample means = {np.std(means):.2f}  "
          f"(theory: sigma/sqrt(n) = {population.std() / np.sqrt(n):.2f})")

plt.tight_layout()
plt.show()
# Try it: change n to 200. What happens to the shape and the spread?
