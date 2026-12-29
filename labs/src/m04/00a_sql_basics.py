# title: 0a. SQL: load EHR tables, JOIN and GROUP BY
import sqlite3
import pandas as pd

BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
con = sqlite3.connect(":memory:")
for name in ["patients", "encounters", "labs"]:
    pd.read_csv(BASE_URL + f"data/ehr_{name}.csv").to_sql(name, con, index=False)
q = lambda sql: pd.read_sql(sql, con)

print(q("""
SELECT p.insurance,
       COUNT(*)                        AS stays,
       COUNT(DISTINCT e.patient_id)    AS patients,
       ROUND(AVG(e.length_of_stay), 2) AS avg_los,
       ROUND(AVG(CASE WHEN e.admission_type = 'Emergency' THEN 1.0 ELSE 0 END), 3) AS share_emergency
FROM encounters e
JOIN patients p ON p.patient_id = e.patient_id
GROUP BY p.insurance
ORDER BY stays DESC
"""))
print(q("SELECT lab_name, unit, COUNT(*) AS n FROM labs GROUP BY lab_name, unit ORDER BY lab_name"))
