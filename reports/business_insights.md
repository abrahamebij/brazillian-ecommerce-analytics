# Business Insights & Recommendations

**Dataset:** Olist Brazilian E-Commerce (Kaggle) | **Tools:** Python, SQLite, SQL
**Scope:** delivered orders only (96,478) unless stated. Currency is Brazilian real (R$).

## Executive Summary

- The marketplace generated **R$15.42M** from **96,478 delivered orders** and **93,358 unique customers**, with an average order value of **R$159.86**.
- **Customer retention is the biggest weakness:** only **3.0%** of customers ordered more than once.
- **Late delivery hurts reviews sharply.** On-time orders average **4.29** stars; orders 8+ days late average **1.73**.
- **Sales are geographically concentrated:** São Paulo, Rio de Janeiro and Minas Gerais account for **62.5%** of revenue.
- **Northeast states have the worst delivery performance** (up to 23.9% late) despite some of the highest order values.
- **Growth stalled in 2018:** after the Nov 2017 peak, monthly orders stayed flat at 6,000-7,000 and revenue slipped from March to August 2018.

## 1. Revenue and Growth

| Metric | Value |
|---|---|
| Total revenue (payment value) | R$15,422,462 |
| Delivered orders | 96,478 |
| Unique customers | 93,358 |
| Average order value | R$159.86 |

- Monthly orders grew from **750 (Jan 2017)** to **4,150 (Sep 2017)**, about 5.5x in nine months.
- **Peak month: Nov 2017** with 7,289 orders and R$1.15M (+53.6% month over month), most likely a Black Friday effect, followed by a 26.9% drop in December.
- **Growth plateaued in 2018.** Orders held at about 6,000-7,000 per month and revenue at R$0.97M-1.13M. From March to August 2018, orders fell 9% and revenue fell 12%.
- **Data note:** Sep-Dec 2016 are near-empty (1 to 265 orders), so trend analysis starts in Jan 2017. Growth percentages before that are artefacts of tiny bases.

## 2. Product Categories

| Category | Revenue (R$) | Share | Orders |
|---|---|---|---|
| health_beauty | 1,233,132 | 9.33% | 8,647 |
| watches_gifts | 1,166,177 | 8.82% | 5,495 |
| bed_bath_table | 1,023,435 | 7.74% | 9,272 |
| sports_leisure | 954,853 | 7.22% | 7,530 |
| computers_accessories | 888,725 | 6.72% | 6,530 |

- The top 5 categories make up **39.8%** of product revenue: a diversified catalogue with no single-category dependency.
- **bed_bath_table has the most orders but ranks third in revenue** (about R$110 per order). **watches_gifts earns more from far fewer orders** (about R$212 per order), so it is a high-value category.
- Category revenue is item price only; it excludes freight.

## 3. Geography

| State | Orders | Revenue (R$) | Share | Avg order value (R$) |
|---|---|---|---|---|
| SP | 40,501 | 5,770,266 | 37.41% | 142.48 |
| RJ | 12,350 | 2,055,690 | 13.33% | 166.45 |
| MG | 11,354 | 1,819,278 | 11.80% | 160.23 |
| RS | 5,345 | 861,802 | 5.59% | 161.24 |
| PR | 4,923 | 781,920 | 5.07% | 158.83 |

- The top 3 states generate **62.5%** of revenue; the top 5 generate **73.2%**.
- **São Paulo city alone contributes R$2.11M (about 13.7%)**, followed by Rio de Janeiro (R$1.11M).
- Smaller northeastern states have higher order values (CE R$208, PE R$194, BA R$182) than São Paulo (R$142).

## 4. Customer Behaviour

- Of 93,358 customers, only **2,801 (3.0%)** placed a second order.
- The business is almost entirely **acquisition-driven**: nearly every customer buys once and never returns.
- Each additional percentage point of repeat rate is worth roughly 930 customers.

## 5. Delivery Performance and Customer Satisfaction

Overall: average delivery time of **12.56 days** and a late rate of **8.11%** (7,826 of 96,470 delivered orders with valid dates).

**Reviews by delivery outcome (vs. the estimated date):**

| Delivery outcome | Orders | Avg review score |
|---|---|---|
| On time or early | 88,163 | 4.29 |
| 1-3 days late | 2,636 | 3.77 |
| 4-7 days late | 1,773 | 2.32 |
| 8+ days late | 3,252 | 1.73 |

- Even a short delay costs about 0.5 stars. A delay of 4+ days drops the score by roughly 2 stars or more.
- The largest single drop (-1.45 stars) happens between "1-3 days late" and "4-7 days late".

**Highest late rates by state:**

| State | Late rate | Avg delivery (days) |
|---|---|---|
| AL | 23.93% | 24.5 |
| MA | 19.67% | 21.6 |
| PI | 15.97% | 19.5 |
| CE | 15.32% | 21.3 |
| SE | 15.22% | 21.5 |
| BA | 14.04% | 19.3 |
| RJ | 13.47% | 15.3 |

- Northeastern states take roughly **double the national average delivery time** and are late 14-24% of the time.
- **Rio de Janeiro, the second-largest market, is also late 13.5% of the time.**

## 6. Sellers

- The top seller earns R$227K (about 1.5% of revenue): **no single-seller dependency**.
- 9 of the top 10 sellers are in São Paulo state.
- Review scores among top sellers range from **3.35 to 4.37**. One top-5 seller has 973 orders but only a 3.35 average, high revenue with poor customer satisfaction.

## 7. Payments

| Method | Share of value |
|---|---|
| Credit card | 78.34% |
| Boleto | 17.92% |
| Voucher | 2.37% |
| Debit card | 1.36% |

- Credit cards dominate. Boleto still carries nearly a fifth of the value, a significant segment without card payments.
- 3 orders have payment type `not_defined` with zero value (a minor data-quality issue).

## Recommendations

| # | Problem | Evidence | Recommended action |
|---|---|---|---|
| 1 | Almost no repeat purchases | 3.0% repeat rate | Launch post-purchase re-engagement (follow-up emails, discount on second order) and track repeat rate as a KPI |
| 2 | Poor delivery in the Northeast | AL 23.9%, MA 19.7% late; about 2x average delivery time | Set more realistic delivery estimates for these states and partner with regional carriers or fulfilment points |
| 3 | Severe delays destroy reviews | 8+ days late: 1.73 stars | Flag orders at risk of passing the estimate by 3+ days and contact customers proactively before they leave a review |
| 4 | High-value markets are poorly served | CE and BA have high order values and high late rates | Prioritise fixing delivery in these states: the revenue upside per order is greater than in SP |
| 5 | Revenue concentration | SP + RJ + MG = 62.5% | Treat the south and northeast as growth markets once delivery is fixed |
| 6 | Seller quality varies | Top-5 seller at 3.35 stars | Monitor revenue and review score together and coach or escalate low-rated high-volume sellers |
| 7 | High-value categories under-exploited | watches_gifts earns about R$212 per order vs about R$110 for bed_bath_table | Promote high-ticket categories in marketing and bundles |
| 8 | Growth plateau in 2018 | Orders flat at 6-7K per month; -9% orders March to August 2018 | Pair retention (#1) with seasonal campaigns: the Nov 2017 spike shows demand responds to promotions |

## Methodology and Limitations

- Source: 8 cleaned tables loaded into SQLite; 11 SQL queries (`sql/business_analysis.sql`); outputs in `reports/query_results/`.
- "Revenue" is total payment value (includes freight) for delivered orders; category and seller revenue use item price only, so the totals are not directly comparable.
- "Late" means delivered after the estimated delivery date.
- The link between delays and review scores is a **correlation**: product quality and other factors also affect reviews.
- Sep-Dec 2016 are excluded from trend interpretation because of very low order volume.
