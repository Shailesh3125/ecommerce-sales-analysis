"""
sql_analysis.py
----------------
Loads sales_data.csv into an in-memory SQLite database and runs the
analysis queries from queries.sql, printing results to the console and
saving them as CSVs for reference (used in the Tableau/Power BI dashboard
and the README summary).

Run: python scripts/sql_analysis.py
"""

import sqlite3
import pandas as pd

# ---- Load data into SQLite ---------------------------------------------
df = pd.read_csv("data/sales_data.csv")

conn = sqlite3.connect(":memory:")
df.to_sql("sales", conn, index=False, if_exists="replace")


def run_query(title, query, save_as=None):
    print(f"\n=== {title} ===")
    result = pd.read_sql_query(query, conn)
    print(result.to_string(index=False))
    if save_as:
        result.to_csv(f"data/{save_as}", index=False)
    return result


# 1. Overview
run_query(
    "Overview",
    """
    SELECT
        COUNT(DISTINCT order_id) AS total_orders,
        SUM(revenue)             AS total_revenue,
        ROUND(AVG(revenue), 2)   AS avg_order_value
    FROM sales;
    """,
)

# 2. Monthly revenue trend
run_query(
    "Monthly Revenue Trend",
    """
    SELECT
        strftime('%Y-%m', order_date) AS month,
        SUM(revenue)                  AS monthly_revenue,
        COUNT(DISTINCT order_id)      AS orders
    FROM sales
    GROUP BY month
    ORDER BY month;
    """,
    save_as="monthly_revenue.csv",
)

# 3. Top 5 products
run_query(
    "Top 5 Products by Revenue",
    """
    SELECT
        product_name, category,
        SUM(quantity) AS units_sold,
        SUM(revenue)  AS total_revenue
    FROM sales
    GROUP BY product_name, category
    ORDER BY total_revenue DESC
    LIMIT 5;
    """,
    save_as="top_products.csv",
)

# 4. Category revenue share
run_query(
    "Revenue by Category",
    """
    SELECT
        category,
        SUM(revenue) AS category_revenue,
        ROUND(100.0 * SUM(revenue) / (SELECT SUM(revenue) FROM sales), 2) AS pct_of_total
    FROM sales
    GROUP BY category
    ORDER BY category_revenue DESC;
    """,
    save_as="category_revenue.csv",
)

# 5. Region revenue
run_query(
    "Revenue by Region",
    """
    SELECT
        region,
        SUM(revenue) AS region_revenue,
        COUNT(DISTINCT order_id) AS orders
    FROM sales
    GROUP BY region
    ORDER BY region_revenue DESC;
    """,
    save_as="region_revenue.csv",
)

# 6. Payment methods
run_query(
    "Payment Method Preference",
    """
    SELECT
        payment_method,
        COUNT(*) AS order_count,
        ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM sales), 2) AS pct_of_orders
    FROM sales
    GROUP BY payment_method
    ORDER BY order_count DESC;
    """,
)

# 7. Customer segmentation
run_query(
    "Customer Segmentation by Spend",
    """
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
    """,
)

conn.close()
print("\nSaved reference CSVs to data/ (monthly_revenue.csv, top_products.csv, "
      "category_revenue.csv, region_revenue.csv) — these feed the charts and "
      "can be plugged directly into Tableau/Power BI.")
