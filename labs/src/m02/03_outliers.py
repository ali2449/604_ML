# title: 3. Outlier detection: z-score and IQR rules
import pandas as pd
import matplotlib.pyplot as plt

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/m02_ab_test_ecommerce.csv")
x = df["time_on_site_min"]

# Rule 1: z-score beyond 3
z = (x - x.mean()) / x.std()
z_flag = z.abs() > 3

# Rule 2: beyond 1.5 * IQR from the quartiles
q1, q3 = x.quantile([0.25, 0.75])
iqr = q3 - q1
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
iqr_flag = (x < low) | (x > high)

print(f"z-score rule flags {z_flag.sum()} visits (> {x.mean() + 3 * x.std():.1f} min)")
print(f"IQR rule flags     {iqr_flag.sum()} visits (> {high:.1f} min)")
print("Flagged by both:", (z_flag & iqr_flag).sum())

plt.figure(figsize=(8, 2.8))
plt.boxplot(x, vert=False, widths=0.6)
plt.axvline(high, color="red", ls="--", label="IQR upper fence")
plt.xlabel("Time on site (minutes)")
plt.legend()
plt.title("Box plot: points past the whiskers are candidate outliers")
plt.show()
