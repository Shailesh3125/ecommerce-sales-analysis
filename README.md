# E-Commerce Sales Analysis

A small end-to-end data analysis project covering **Python, SQL, and dashboarding** —
built to demonstrate the core skills used in product/data analyst roles:
cleaning and structuring data, querying it with SQL, exploring it with Python,
and visualizing the results.

## Project Overview

This project analyzes ~5,000 simulated e-commerce orders (Jan 2024 - Dec 2025)
across 12 products, 4 regions, and 5 payment methods, answering business
questions like:

- What does the monthly revenue trend look like?
- Which products and categories drive the most revenue?
- How does revenue break down by region?
- Which payment methods do customers prefer?
- How can customers be segmented by lifetime value?

## Tech Stack

| Tool                  | Used for                                      |
|-----------------------|------------------------------------------------|
| Python (pandas)       | Data generation, cleaning, exploratory analysis |
| SQL (SQLite)          | Aggregation queries, KPIs, segmentation        |
| Matplotlib            | Static chart generation                        |
| Tableau / Power BI    | Interactive dashboard (see below)              |

## Project Structure

```
ecommerce-sales-analysis/
├── data/
│   └── sales_data.csv          # Raw dataset (order-level transactions)
├── scripts/
│   ├── generate_data.py        # Generates the synthetic dataset
│   ├── sql_analysis.py         # Loads data into SQLite, runs SQL queries
│   └── python_analysis.py      # pandas + matplotlib exploratory analysis
├── charts/                     # Output charts (PNG)
├── queries.sql                 # Standalone SQL queries (readable reference)
└── README.md
```

## Key Insights

- **Electronics and Home** categories together drive ~75% of total revenue.
- **Office Chair** and **Smart Watch** are the top revenue-generating products.
- **North region** leads in both order volume and total revenue.
- **UPI** is the most preferred payment method (~35% of orders).
- Customer segmentation shows a small **"High Value"** group (~32% of
  customers) contributes disproportionately to lifetime revenue —
  a natural target for retention campaigns.

## Sample Visuals

**Monthly Revenue Trend**
![Monthly Revenue](charts/monthly_revenue_trend.png)

**Top 5 Products by Revenue**
![Top Products](charts/top_products.png)

**Revenue Share by Category**
![Category Share](charts/category_share.png)

## How to Run

```bash
pip install pandas numpy matplotlib

python scripts/generate_data.py     # creates data/sales_data.csv
python scripts/sql_analysis.py      # runs SQL queries, saves summary CSVs
python scripts/python_analysis.py   # generates charts in charts/
```

## Building the Tableau / Power BI Dashboard

The cleaned dataset (`data/sales_data.csv`) and the summary tables produced
by `sql_analysis.py` (`monthly_revenue.csv`, `top_products.csv`,
`category_revenue.csv`, `region_revenue.csv`) are designed to be dropped
straight into Tableau Public or Power BI Desktop (both free) to build an
interactive dashboard with:

- A revenue trend line with month/year filters
- A product/category breakdown with drill-down
- A region map or bar chart
- A customer segment view

This mirrors how a real analyst would move from raw data → SQL → Python
exploration → BI dashboard.

## Next Steps

- Add cohort-based retention analysis
- Extend segmentation with RFM (Recency, Frequency, Monetary) scoring
- Automate the pipeline with a scheduled script or Airflow DAG
