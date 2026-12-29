# title: 7. Proxies and data quality
import pandas as pd
BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/readmissions.csv")
print("Race is not a feature, but area deprivation and insurance carry part of that information:")
print(df.groupby("race_ethnicity").agg(mean_adi=("adi_decile", "mean"),
      medicaid_or_selfpay=("insurance", lambda s: s.isin(["Medicaid", "Self-pay"]).mean())).round(2))
print("\nShare of discharges with an HbA1c result, by insurance (the model knows less about some patients):")
print(df.assign(has_hba1c=df.hba1c.notna()).groupby("insurance").has_hba1c.mean().round(2))
