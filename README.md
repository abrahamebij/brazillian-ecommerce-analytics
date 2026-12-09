# Brazilian E-Commerce Sales & Business Intelligence Analysis

An end-to-end analytics project on the [Olist Brazilian E-Commerce dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce): raw CSVs → cleaned data (Python) → relational database (SQLite) → business analysis (SQL) → insights and recommendations.

<img width="1344" height="756" alt="1b5d3523-1f95-452c-84c5-47cbbf2c185c" src="https://github.com/user-attachments/assets/444c9a29-ba3d-4e79-9dab-e168bcc0873f" />


## Business Questions

- How much revenue does the business generate, and how has it trended?
- Which product categories, states and cities drive sales?
- How long does delivery take, and what share of orders arrive late?
- How does delivery performance affect customer reviews?
- What actionable improvements can the business make?

## Key Findings

Full write-up: [`reports/business_insights.md`](reports/business_insights.md)

- **R$15.42M** revenue from **96,478 delivered orders** and 93,358 customers (average order value R$159.86).
- **Only 3.0% of customers buy twice**: the business is almost entirely acquisition-driven.
- **Late delivery destroys reviews:** 4.29 stars on time vs 1.73 stars when 8+ days late.
- **Northeast states are the weakest on delivery** (Alagoas 23.9% late, Maranhão 19.7%), yet have some of the highest order values.
- **62.5% of revenue** comes from three states (SP, RJ, MG).
- **Growth plateaued in 2018** after a Nov 2017 peak (7,289 orders in a month).

## Tech Stack

| Tool | Purpose |
|---|---|
| Python (Pandas, NumPy) | Data cleaning and preparation |
| SQLite | Relational database |
| SQL | Business analysis (JOINs, CTEs, window functions) |
| Git & GitHub | Version control |

## Repository Structure

```
├── data/
│   ├── raw/                  # original Kaggle CSVs (not committed)
│   └── processed/            # cleaned CSVs (generated)
├── src/
│   ├── data_cleaning.py      # raw -> processed CSVs
│   ├── load_to_sqlite.py     # builds the database and verifies it
│   └── run_analysis.py       # runs all SQL queries, saves results
├── sql/
│   ├── schema.sql            # tables, primary and foreign keys, indexes
│   └── business_analysis.sql # 11 analysis queries
├── reports/
│   ├── business_insights.md  # findings and recommendations
│   └── query_results/        # CSV output of every query
├── README.md
└── requirements.txt
```

## Workflow

1. **Cleaning** (`data_cleaning.py`): removed duplicates, handled missing values, converted dates, translated category names, aggregated payments, items and reviews, calculated delivery duration and a late-delivery flag. Output: 8 processed CSVs.
2. **Database** (`schema.sql`, `load_to_sqlite.py`): 8 tables with primary and foreign keys and indexes. Loading is verified by row counts and a foreign-key check (0 violations).
3. **Analysis** (`business_analysis.sql`): 11 queries covering KPIs, monthly growth, categories, geography, repeat customers, sellers, delivery, reviews and payments. Techniques: multi-table JOINs, CTEs, window functions (`LAG`, `SUM() OVER`), `CASE` bucketing and date functions.
4. **Insights** (`business_insights.md`): findings, supporting figures and prioritised recommendations.

## How to Reproduce

```sh
pip install -r requirements.txt
# 1. Download the dataset from Kaggle into data/raw/
python src/data_cleaning.py
python src/load_to_sqlite.py
python src/run_analysis.py
```

## Limitations and Next Steps

- Review-vs-delivery results are correlations; product quality also affects reviews.
- Dataset covers Sep 2016 to Aug 2018; 2016 months are too sparse for trend analysis.
- Planned: interactive Power BI dashboard (executive overview, sales, customers, delivery) and customer cohort / RFM analysis.

## Author

Abraham Ebijuni | Data source: Olist, via Kaggle (public dataset)
