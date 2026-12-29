# title: 5. Encoding categories: one-hot and ordinal
import pandas as pd
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder

df = pd.DataFrame({
    "city": ["Raleigh", "Durham", "Greensboro", "Raleigh", "Charlotte"],
    "plan": ["Basic", "Premium", "Standard", "Basic", "Standard"],
})

onehot = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
city_encoded = onehot.fit_transform(df[["city"]])
print("One-hot columns:", list(onehot.get_feature_names_out()))
print(city_encoded)

# Plan has a natural order, so an ordinal code keeps that information
ordinal = OrdinalEncoder(categories=[["Basic", "Standard", "Premium"]])
df["plan_code"] = ordinal.fit_transform(df[["plan"]]).ravel()
print(df)

# A city never seen in training becomes all zeros instead of an error
print("\nUnseen city 'Asheville' ->", onehot.transform(pd.DataFrame({"city": ["Asheville"]})))
