# title: 1. Frame the problem: prevalence and the do-nothing baseline
import pandas as pd

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
df = pd.read_csv(BASE_URL + "data/readmissions.csv", parse_dates=["admit_date", "discharge_date"])
df = df[df["discharge_date"] < "2025-01-01"]          # 2023 and 2024

prev = df["readmit_30d"].mean()
print(f"{len(df):,} discharges from {df.patient_id.nunique():,} patients")
print(f"30-day readmission rate: {prev:.3f}")
print(f"accuracy of predicting 'no readmission' for everyone: {1 - prev:.3f}")
print("\nReadmission rate by diagnosis group:")
print(df.groupby("dx_group")["readmit_30d"].agg(["mean", "size"]).sort_values("mean", ascending=False).round(3))
