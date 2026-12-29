"""Generate the synthetic healthcare datasets used in Modules 4, 7, 9, 11 and 14.

All data are SYNTHETIC (no real patients). Fixed seed, so running this again gives the same files.

Outputs (in data/):
  ehr_patients.csv     one row per patient (demographics)
  ehr_encounters.csv   one row per inpatient stay (dates, diagnosis group, disposition, ...)
  ehr_labs.csv         one row per lab result at discharge (long format)
  readmissions.csv     one row per discharge with point-in-time features and the 30-day readmission label
                       (the table Module 4's SQL section builds from the three EHR tables)
  ed_daily_visits.csv  daily emergency department visits, 2021-2025 (Module 11)

Run from the repository root:  python tools/make_health_data.py
"""
import os
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data")
rng = np.random.default_rng(604)

# ------------------------------------------------------------------ patients
N = 2600
race = rng.choice(["White", "Black", "Hispanic", "Asian", "Other"], size=N, p=[0.55, 0.25, 0.11, 0.05, 0.04])
age = np.clip(rng.normal(64, 15, N), 18, 98).round().astype(int)
sex = rng.choice(["F", "M"], size=N, p=[0.52, 0.48])
# Insurance depends on age (Medicare 65+) and, in this synthetic population, on race (structural differences).
ins = []
for a, r in zip(age, race):
    if a >= 65:
        p = [0.80, 0.08, 0.10, 0.02]
    else:
        med = 0.30 if r in ("Black", "Hispanic") else 0.14
        selfpay = 0.10 if r in ("Black", "Hispanic") else 0.05
        p = [0.06, med, 1 - 0.06 - med - selfpay, selfpay]
    ins.append(rng.choice(["Medicare", "Medicaid", "Commercial", "Self-pay"], p=p))
ins = np.array(ins)
# Area deprivation index decile (1 = least deprived, 10 = most), correlated with race and insurance.
adi_mean = 4.5 + 1.6 * np.isin(race, ["Black", "Hispanic"]) + 1.4 * np.isin(ins, ["Medicaid", "Self-pay"])
adi = np.clip(np.round(rng.normal(adi_mean, 2.0)), 1, 10).astype(int)
frailty = rng.gamma(2.0, 0.5, N) * (1 + (age - 60) / 80) * (1 + 0.04 * (adi - 5))
campus = rng.choice(["Main", "North"], size=N, p=[0.65, 0.35])
birth_year = 2023 - age
patients = pd.DataFrame({"patient_id": np.arange(100001, 100001 + N), "birth_year": birth_year, "sex": sex,
                         "race_ethnicity": race, "insurance": ins, "adi_decile": adi, "home_campus": campus})

# ------------------------------------------------------------------ encounters
DX = ["Heart failure", "COPD", "Pneumonia", "Diabetes", "Sepsis", "Orthopedic", "Other"]
DX_P = [0.14, 0.11, 0.13, 0.10, 0.08, 0.14, 0.30]
DX_RISK = {"Heart failure": 0.55, "COPD": 0.45, "Pneumonia": 0.15, "Diabetes": 0.30, "Sepsis": 0.35, "Orthopedic": -0.55, "Other": 0.0}
start, end = pd.Timestamp("2023-01-01"), pd.Timestamp("2025-12-31")
rows, labs = [], []
enc_id = 500001
for i in range(N):
    pid = patients.patient_id[i]
    t = start + pd.Timedelta(days=int(rng.exponential(420 / (0.6 + frailty[i]))))
    prev_dx = None
    while t <= end:
        a = age[i] + (t.year - 2023)
        dx = rng.choice(DX, p=DX_P) if prev_dx is None or rng.random() > 0.45 else prev_dx
        adm_type = rng.choice(["Emergency", "Urgent", "Elective"], p=[0.12, 0.08, 0.80] if dx == "Orthopedic" else [0.70, 0.18, 0.12])
        los = int(np.clip(round(rng.lognormal(1.25 + 0.25 * (dx == "Sepsis") + 0.004 * (a - 60), 0.55)), 1, 40))
        charlson = int(np.clip(rng.poisson(1.0 + 1.6 * frailty[i] + 0.8 * (dx in ("Heart failure", "COPD", "Diabetes"))), 0, 12))
        n_meds = int(np.clip(rng.poisson(5 + 1.2 * charlson + 0.08 * (a - 60)), 0, 40))
        hb = round(float(np.clip(rng.normal(12.6 - 0.35 * charlson / 2 - 0.6 * (sex[i] == "F") - 0.6 * (dx == "Sepsis"), 1.6), 6, 18)), 1)
        na = round(float(np.clip(rng.normal(138.5 - 1.2 * (dx == "Heart failure"), 3.2), 120, 152)), 0)
        cr = round(float(np.clip(rng.lognormal(np.log(1.0 + 0.12 * charlson + 0.25 * (dx in ("Heart failure", "Sepsis"))), 0.35), 0.3, 9)), 2)
        bun = round(float(np.clip(rng.normal(16 + 9 * (cr - 1), 6), 4, 120)), 0)
        hba1c = round(float(np.clip(rng.normal(8.4 if dx == "Diabetes" else 6.0 + 0.15 * charlson, 1.3), 4.5, 15)), 1)
        # HbA1c is not always measured; less often for self-pay patients (differential missingness).
        p_hba1c = 0.92 if dx == "Diabetes" else (0.30 if ins[i] == "Self-pay" else 0.55)
        disp_p = [0.62, 0.18, 0.15, 0.05] if a < 75 else [0.40, 0.25, 0.32, 0.03]
        disp = rng.choice(["Home", "Home health", "Skilled nursing", "Left AMA"], p=disp_p)
        admit = t
        discharge = admit + pd.Timedelta(days=los)
        # Hazard of the next admission after this discharge.
        lin = (-3.42 + 1.3 * DX_RISK[dx] + 0.16 * charlson + 0.025 * (los - 4) + 1.1 * (disp == "Left AMA")
               + 0.35 * (disp == "Skilled nursing") + 0.55 * (hb < 10) + 0.40 * (n_meds >= 15) + 0.45 * (cr > 2.0) + 0.012 * (a - 64)
               + 0.04 * (adi[i] - 5) + 0.25 * (ins[i] == "Medicaid") + 0.45 * np.log(frailty[i] + 0.2)
               + 0.35 * (abs(na - 139) > 5) + 0.35 * (los >= 10) * (a >= 75))
        # A heart failure transition clinic opens on 2025-04-01 and lowers HF readmissions (concept drift).
        if dx == "Heart failure" and discharge >= pd.Timestamp("2025-04-01"):
            lin -= 0.45
        p30 = 1 / (1 + np.exp(-lin))
        if rng.random() < p30:
            gap = int(rng.integers(1, 31))
        else:
            gap = int(31 + rng.exponential(300 / (0.5 + frailty[i])))
        rows.append(dict(encounter_id=enc_id, patient_id=pid, admit_date=admit.date(), discharge_date=discharge.date(),
                         admission_type=adm_type, dx_group=dx, length_of_stay=los, charlson_index=charlson,
                         n_medications=n_meds, discharge_disposition=disp, campus=campus[i] if rng.random() > 0.15 else ("North" if campus[i] == "Main" else "Main")))
        cr_reported, unit = cr, "mg/dL"
        # Data-quality drift: from 2025-07-01 the North campus lab reports creatinine in umol/L.
        if rows[-1]["campus"] == "North" and discharge >= pd.Timestamp("2025-07-01"):
            cr_reported, unit = round(cr * 88.4, 0), "umol/L"
        for name, val, u, keep in [("hemoglobin", hb, "g/dL", 0.98), ("sodium", na, "mmol/L", 0.99), ("creatinine", cr_reported, unit, 0.97),
                                   ("bun", bun, "mg/dL", 0.95), ("hba1c", hba1c, "%", p_hba1c)]:
            if rng.random() < keep:
                labs.append(dict(encounter_id=enc_id, lab_name=name, value=val, unit=u))
        enc_id += 1
        prev_dx = dx
        t = discharge + pd.Timedelta(days=gap)
enc = pd.DataFrame(rows)
labs = pd.DataFrame(labs)

# ------------------------------------------------------------------ readmissions feature table (what the SQL builds)
e = enc.merge(patients, on="patient_id").sort_values(["patient_id", "admit_date"]).reset_index(drop=True)
e["admit_date"] = pd.to_datetime(e["admit_date"]); e["discharge_date"] = pd.to_datetime(e["discharge_date"])
e["next_admit"] = e.groupby("patient_id")["admit_date"].shift(-1)
e["prev_discharge"] = e.groupby("patient_id")["discharge_date"].shift(1)
e["days_to_next_admit"] = (e["next_admit"] - e["discharge_date"]).dt.days
e["readmit_30d"] = (e["days_to_next_admit"] <= 30).astype(int)
e["days_since_last_discharge"] = (e["admit_date"] - e["prev_discharge"]).dt.days


def prior_count(g):
    d = g["admit_date"].values
    out = []
    for k in range(len(d)):
        out.append(int(((d[:k] >= d[k] - np.timedelta64(365, "D")) & (d[:k] < d[k])).sum()))
    return pd.Series(out, index=g.index)


e["prior_admits_12m"] = e.groupby("patient_id", group_keys=False).apply(prior_count)
e["age"] = e["admit_date"].dt.year - e["birth_year"]
wide = labs.pivot(index="encounter_id", columns="lab_name", values="value").reset_index()
e = e.merge(wide, on="encounter_id", how="left")
# Only discharges with a full 30-day follow-up window inside the data.
e = e[e["discharge_date"] <= pd.Timestamp("2025-11-30")].copy()
cols = ["encounter_id", "patient_id", "admit_date", "discharge_date", "campus", "age", "sex", "race_ethnicity", "insurance",
        "adi_decile", "admission_type", "dx_group", "length_of_stay", "charlson_index", "n_medications",
        "prior_admits_12m", "days_since_last_discharge", "hemoglobin", "sodium", "creatinine", "bun", "hba1c",
        "discharge_disposition", "readmit_30d"]
ra = e[cols].sort_values("discharge_date").reset_index(drop=True)
ra["admit_date"] = ra["admit_date"].dt.date; ra["discharge_date"] = ra["discharge_date"].dt.date

# ------------------------------------------------------------------ ED daily visits
days = pd.date_range("2021-01-01", "2025-12-31", freq="D")
tt = np.arange(len(days)) / 365.25
dow = days.day_of_week.values
dow_eff = np.array([1.12, 1.05, 1.00, 0.98, 1.00, 0.92, 0.93])[dow]
doy = days.day_of_year.values
season = 1 + 0.07 * np.cos(2 * np.pi * (doy - 15) / 365.25) + 0.03 * np.cos(4 * np.pi * (doy - 200) / 365.25)
flu = np.zeros(len(days))
for yr, peak, height in [(2021, "2022-01-05", 0.05), (2022, "2022-12-10", 0.22), (2023, "2024-01-02", 0.16), (2024, "2025-02-01", 0.24), (2025, "2025-12-20", 0.18)]:
    d = (days - pd.Timestamp(peak)).days.values
    flu += height * np.exp(-0.5 * (d / 18.0) ** 2)
temp = 60 - 19 * np.cos(2 * np.pi * (doy - 20) / 365.25) + rng.normal(0, 6, len(days))
heat = 0.05 * np.clip(temp - 88, 0, None) / 5
hol = pd.to_datetime(["2021-01-01", "2021-07-04", "2021-11-25", "2021-12-25", "2022-01-01", "2022-07-04", "2022-11-24", "2022-12-25",
                      "2023-01-01", "2023-07-04", "2023-11-23", "2023-12-25", "2024-01-01", "2024-07-04", "2024-11-28", "2024-12-25",
                      "2025-01-01", "2025-07-04", "2025-11-27", "2025-12-25"])
is_hol = days.isin(hol).astype(int)
covid = 1 - 0.18 * np.exp(-tt / 0.35)      # lower visits early in 2021, recovering
mu = 168 * (1 + 0.035 * tt) * dow_eff * season * (1 + flu) * (1 + heat) * (1 - 0.15 * is_hol) * covid
visits = rng.negative_binomial(300, 300 / (300 + mu))
ed = pd.DataFrame({"date": days.date, "visits": visits, "temp_max_f": temp.round(0).astype(int), "is_holiday": is_hol})

os.makedirs(OUT, exist_ok=True)
patients.to_csv(os.path.join(OUT, "ehr_patients.csv"), index=False)
enc.to_csv(os.path.join(OUT, "ehr_encounters.csv"), index=False)
labs.to_csv(os.path.join(OUT, "ehr_labs.csv"), index=False)
ra.to_csv(os.path.join(OUT, "readmissions.csv"), index=False)
ed.to_csv(os.path.join(OUT, "ed_daily_visits.csv"), index=False)
print("patients", patients.shape, "encounters", enc.shape, "labs", labs.shape, "readmissions", ra.shape,
      "rate %.3f" % ra.readmit_30d.mean(), "ed", ed.shape)
