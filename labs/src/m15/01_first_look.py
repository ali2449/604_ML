# title: 1. First look at the data
import pandas as pd

df = pd.read_csv('breast_cancer_wisconsin.csv')
print("Shape:", df.shape)
print(df["diagnosis"].value_counts())
df.head()
