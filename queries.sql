-- =====================================================================
-- queries.sql
-- SQL analysis queries for the e-commerce sales dataset (sales_data.csv
-- loaded into a table called `sales`).
--
-- These can be run directly in sqlite3, MySQL, or Postgres (minor syntax
-- tweaks may be needed for date functions depending on engine).
-- =====================================================================

-- 1. Total revenue and orders overview
SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(revenue)             AS total_revenue,
    ROUND(AVG(revenue), 2)   AS avg_order_value
FROM sales;


-- 2. Monthly revenue trend
SELECT
    strftime('%Y-%m', order_date) AS month,
    SUM(revenue)                  AS monthly_revenue,
    COUNT(DISTINCT order_id)      AS orders
FROM sales
GROUP BY month
ORDER BY month;


-- 3. Top 5 best-selling products by revenue
SELECT
    product_name,
    category,
    SUM(quantity)  AS units_sold,
    SUM(revenue)   AS total_revenue
FROM sales
GROUP BY product_name, category
ORDER BY total_revenue DESC
LIMIT 5;


-- 4. Revenue contribution by category
SELECT
    category,
    SUM(revenue) AS category_revenue,
    ROUND(100.0 * SUM(revenue) / (SELECT SUM(revenue) FROM sales), 2) AS pct_of_total
FROM sales
GROUP BY category
ORDER BY category_revenue DESC;


-- 5. Revenue by region
SELECT
    region,
    SUM(revenue)              AS region_revenue,
    COUNT(DISTINCT order_id)  AS orders
FROM sales
GROUP BY region
ORDER BY region_revenue DESC;


-- 6. Most preferred payment method
SELECT
    payment_method,
    COUNT(*) AS order_count,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM sales), 2) AS pct_of_orders
FROM sales
GROUP BY payment_method
ORDER BY order_count DESC;


-- 7. Top 10 customers by lifetime spend (customer segmentation basis)
SELECT
    customer_id,
    COUNT(DISTINCT order_id) AS orders_placed,
    SUM(revenue)             AS lifetime_value
FROM sales
GROUP BY customer_id
ORDER BY lifetime_value DESC
LIMIT 10;


-- 8. Customer segmentation: bucket customers by total spend
SELECT
    CASE
        WHEN total_spend >= 10000 THEN 'High Value'
        WHEN total_spend >= 4000  THEN 'Mid Value'
        ELSE 'Low Value'
    END AS segment,
    COUNT(*) AS num_customers,
    ROUND(AVG(total_spend), 2) AS avg_spend
FROM (
    SELECT customer_id, SUM(revenue) AS total_spend
    FROM sales
    GROUP BY customer_id
) customer_totals
GROUP BY segment
ORDER BY avg_spend DESC;
