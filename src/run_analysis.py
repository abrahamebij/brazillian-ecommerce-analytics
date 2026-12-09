"""Run every query in sql/business_analysis.sql, print results, save CSVs."""
import re
import sqlite3
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "reports" / "query_results"
OUT.mkdir(parents=True, exist_ok=True)

text = (ROOT / "sql" / "business_analysis.sql").read_text()
blocks = re.split(r"^-- name: ", text, flags=re.M)[1:]

conn = sqlite3.connect(ROOT / "data" / "olist.db")
for block in blocks:
    name, _, sql = block.partition("\n")
    name = name.strip()
    df = pd.read_sql_query(sql.strip().rstrip(";"), conn)
    df.to_csv(OUT / f"{name}.csv", index=False)
    print(f"\n== {name}")
    print(df.head(12).to_string(index=False))
conn.close()
