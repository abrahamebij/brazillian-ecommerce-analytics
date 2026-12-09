"""Create the SQLite database from sql/schema.sql and load the processed CSVs."""
import sqlite3
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "olist.db"
PROCESSED = ROOT / "data" / "processed"

# Load order respects foreign keys (parents first)
TABLES = ["customers", "sellers", "products", "orders",
          "order_items", "payments", "reviews", "order_summary"]


def main():
    conn = sqlite3.connect(DB_PATH)
    conn.executescript((ROOT / "sql" / "schema.sql").read_text())

    for table in TABLES:
        df = pd.read_csv(PROCESSED / f"{table}.csv", dtype={
            "customer_zip_code_prefix": str, "seller_zip_code_prefix": str})
        df.to_sql(table, conn, if_exists="append", index=False)
        print(f"{table:14s} {len(df):>8,} rows loaded")

    conn.commit()

    print("\nVerification")
    for table in TABLES:
        n = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        print(f"{table:14s} {n:>8,}")

    conn.execute("PRAGMA foreign_keys = ON")
    bad = conn.execute("PRAGMA foreign_key_check").fetchall()
    print(f"\nForeign key violations: {len(bad)}")
    conn.close()


if __name__ == "__main__":
    main()
