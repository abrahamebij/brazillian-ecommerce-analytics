-- Olist business analysis (SQLite). Revenue = delivered orders only unless noted.

-- name: 01_kpis
SELECT COUNT(*)                              AS delivered_orders,
       COUNT(DISTINCT customer_unique_id)    AS unique_customers,
       ROUND(SUM(total_payment), 2)          AS total_revenue,
       ROUND(AVG(total_payment), 2)          AS avg_order_value
FROM order_summary
WHERE order_status = 'delivered';

-- name: 02_monthly_revenue_growth
WITH monthly AS (
    SELECT strftime('%Y-%m', order_purchase_timestamp) AS month,
           COUNT(*)                                    AS orders,
           ROUND(SUM(total_payment), 2)                AS revenue
    FROM order_summary
    WHERE order_status = 'delivered' AND order_purchase_timestamp >= '2017-01-01'
    GROUP BY 1
)
SELECT month, orders, revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (ORDER BY month))
             / LAG(revenue) OVER (ORDER BY month), 1) AS mom_growth_pct
FROM monthly
ORDER BY month;

-- name: 03_top_categories
SELECT COALESCE(p.product_category_name_english, 'unknown') AS category,
       COUNT(DISTINCT oi.order_id)                          AS orders,
       ROUND(SUM(oi.price), 2)                              AS revenue,
       ROUND(100.0 * SUM(oi.price) / SUM(SUM(oi.price)) OVER (), 2) AS pct_of_revenue
FROM order_items oi
JOIN orders   o ON o.order_id   = oi.order_id
JOIN products p ON p.product_id = oi.product_id
WHERE o.order_status = 'delivered'
GROUP BY 1
ORDER BY revenue DESC
LIMIT 15;

-- name: 04_revenue_by_state
SELECT customer_state,
       COUNT(*)                     AS orders,
       ROUND(SUM(total_payment), 2) AS revenue,
       ROUND(AVG(total_payment), 2) AS avg_order_value,
       ROUND(100.0 * SUM(total_payment) / SUM(SUM(total_payment)) OVER (), 2) AS pct_of_revenue
FROM order_summary
WHERE order_status = 'delivered'
GROUP BY customer_state
ORDER BY revenue DESC;

-- name: 05_top_cities
SELECT customer_city, customer_state,
       COUNT(*)                     AS orders,
       ROUND(SUM(total_payment), 2) AS revenue
FROM order_summary
WHERE order_status = 'delivered'
GROUP BY customer_city, customer_state
ORDER BY revenue DESC
LIMIT 10;

-- name: 06_repeat_customers
WITH c AS (
    SELECT customer_unique_id, COUNT(*) AS n_orders
    FROM order_summary
    WHERE order_status = 'delivered'
    GROUP BY customer_unique_id
)
SELECT COUNT(*)                                       AS customers,
       SUM(n_orders > 1)                              AS repeat_customers,
       ROUND(100.0 * SUM(n_orders > 1) / COUNT(*), 2) AS repeat_rate_pct
FROM c;

-- name: 07_top_sellers
SELECT oi.seller_id, s.seller_state,
       COUNT(DISTINCT oi.order_id)           AS orders,
       ROUND(SUM(oi.price), 2)               AS revenue,
       ROUND(AVG(os.average_review_score), 2) AS avg_review_score
FROM order_items oi
JOIN sellers       s  ON s.seller_id  = oi.seller_id
JOIN order_summary os ON os.order_id  = oi.order_id
WHERE os.order_status = 'delivered'
GROUP BY oi.seller_id, s.seller_state
ORDER BY revenue DESC
LIMIT 10;

-- name: 08_delivery_by_state
SELECT customer_state,
       COUNT(*)                                      AS orders,
       ROUND(AVG(delivery_days), 1)                  AS avg_delivery_days,
       ROUND(100.0 * AVG(late_delivery), 2)          AS late_rate_pct
FROM order_summary
WHERE order_status = 'delivered' AND delivery_days IS NOT NULL
GROUP BY customer_state
ORDER BY late_rate_pct DESC;

-- name: 09_late_rate_by_month
SELECT strftime('%Y-%m', order_purchase_timestamp) AS month,
       COUNT(*)                                    AS orders,
       ROUND(100.0 * AVG(late_delivery), 2)        AS late_rate_pct
FROM order_summary
WHERE order_status = 'delivered' AND delivery_days IS NOT NULL
GROUP BY 1
ORDER BY 1;

-- name: 10_review_vs_delivery
SELECT CASE
         WHEN julianday(order_delivered_customer_date) <= julianday(order_estimated_delivery_date) THEN '1. On time or early'
         WHEN julianday(order_delivered_customer_date) - julianday(order_estimated_delivery_date) <= 3 THEN '2. 1-3 days late'
         WHEN julianday(order_delivered_customer_date) - julianday(order_estimated_delivery_date) <= 7 THEN '3. 4-7 days late'
         ELSE '4. 8+ days late'
       END                                   AS delivery_bucket,
       COUNT(*)                              AS orders,
       ROUND(AVG(average_review_score), 2)   AS avg_review_score
FROM order_summary
WHERE order_status = 'delivered'
  AND order_delivered_customer_date IS NOT NULL
  AND average_review_score IS NOT NULL
GROUP BY 1
ORDER BY 1;

-- name: 11_payment_methods
SELECT payment_type,
       COUNT(DISTINCT order_id)      AS orders,
       ROUND(SUM(payment_value), 2)  AS total_value,
       ROUND(100.0 * SUM(payment_value) / SUM(SUM(payment_value)) OVER (), 2) AS pct_of_value
FROM payments
GROUP BY payment_type
ORDER BY total_value DESC;
