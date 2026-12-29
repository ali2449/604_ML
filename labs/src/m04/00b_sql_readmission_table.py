# title: 0b. SQL window functions: build the readmission table
import sqlite3
import pandas as pd

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
con = sqlite3.connect(":memory:")
for name in ["patients", "encounters", "labs"]:
    pd.read_csv(BASE_URL + f"data/ehr_{name}.csv").to_sql(name, con, index=False)

sql = """
WITH enc AS (
    SELECT e.*, LAG(discharge_date) OVER w AS prev_discharge, LEAD(admit_date) OVER w AS next_admit
    FROM encounters e
    WINDOW w AS (PARTITION BY patient_id ORDER BY admit_date)
),
prior AS (   -- admissions in the 365 days BEFORE this one: point-in-time correct
    SELECT a.encounter_id, COUNT(b.encounter_id) AS prior_admits_12m
    FROM encounters a LEFT JOIN encounters b
      ON b.patient_id = a.patient_id AND b.admit_date < a.admit_date AND b.admit_date >= date(a.admit_date, '-365 days')
    GROUP BY a.encounter_id
)
SELECT enc.encounter_id, enc.patient_id, enc.discharge_date, enc.dx_group, prior.prior_admits_12m,
       CAST(julianday(enc.admit_date) - julianday(enc.prev_discharge) AS INT) AS days_since_last_discharge,
       CASE WHEN julianday(enc.next_admit) - julianday(enc.discharge_date) <= 30 THEN 1 ELSE 0 END AS readmit_30d
FROM enc JOIN prior ON prior.encounter_id = enc.encounter_id
WHERE enc.discharge_date <= '2025-11-30'      -- complete 30-day follow-up only
"""
table = pd.read_sql(sql, con)
print(table.shape, "readmission rate", round(table.readmit_30d.mean(), 3))
print(table.groupby("dx_group").readmit_30d.mean().sort_values(ascending=False).round(3))

ref = pd.read_csv(BASE_URL + "data/readmissions.csv")
m = table.merge(ref[["encounter_id", "readmit_30d", "prior_admits_12m"]], on="encounter_id", suffixes=("", "_ref"))
print("\nmatches the course file:", (m.readmit_30d == m.readmit_30d_ref).all() and (m.prior_admits_12m == m.prior_admits_12m_ref).all())
