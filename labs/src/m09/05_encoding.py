# title: 5. Encoding categories: one-hot versus target encoding
import pandas as pd
from sklearn.preprocessing import OneHotEncoder, TargetEncoder

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "housing_sample_dataset.csv")

onehot = OneHotEncoder(sparse_output=False).fit(df[["neighborhood"]])
print("One-hot columns:", list(onehot.get_feature_names_out()))

# Target encoding replaces each category with a (cross-fitted) average of the target
te = TargetEncoder(target_type="continuous", random_state=0)
encoded = te.fit_transform(df[["neighborhood"]], df["price_usd"])
out = pd.DataFrame({"neighborhood": df["neighborhood"], "target_encoded": encoded.ravel().round(0)})
print("\nTarget-encoded value per neighborhood (training-time, cross-fitted):")
print(out.groupby("neighborhood")["target_encoded"].mean().round(0))
print("\nUse target encoding for categories with many levels; fit_transform cross-fits to limit leakage.")
