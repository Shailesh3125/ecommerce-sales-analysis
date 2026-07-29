"""
python_analysis.py
-------------------
Exploratory analysis of the sales dataset using pandas, with charts
saved to charts/ (matplotlib). These same insights are what the
Tableau/Power BI dashboard visualizes interactively.

Run: python scripts/python_analysis.py
"""

import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams["figure.dpi"] = 120
plt.style.use("seaborn-v0_8-whitegrid")

df = pd.read_csv("data/sales_data.csv", parse_dates=["order_date"])
df["month"] = df["order_date"].dt.to_period("M").astype(str)

# ------------------------------------------------------------------ #
# 1. Monthly revenue trend
# ------------------------------------------------------------------ #
monthly = df.groupby("month")["revenue"].sum()

fig, ax = plt.subplots(figsize=(10, 4.5))
monthly.plot(ax=ax, marker="o", color="#2563eb", linewidth=2)
ax.set_title("Monthly Revenue Trend (2024-2025)", fontsize=13, weight="bold")
ax.set_ylabel("Revenue (Rs.)")
ax.set_xlabel("")
ax.tick_params(axis="x", rotation=45)
fig.tight_layout()
fig.savefig("charts/monthly_revenue_trend.png")
plt.close(fig)

# ------------------------------------------------------------------ #
# 2. Top 5 products by revenue
# ------------------------------------------------------------------ #
top_products = (
    df.groupby("product_name")["revenue"].sum().sort_values(ascending=False).head(5)
)

fig, ax = plt.subplots(figsize=(8, 4.5))
top_products.sort_values().plot(kind="barh", ax=ax, color="#16a34a")
ax.set_title("Top 5 Products by Revenue", fontsize=13, weight="bold")
ax.set_xlabel("Revenue (Rs.)")
ax.set_ylabel("")
fig.tight_layout()
fig.savefig("charts/top_products.png")
plt.close(fig)

# ------------------------------------------------------------------ #
# 3. Revenue share by category (donut chart)
# ------------------------------------------------------------------ #
category_rev = df.groupby("category")["revenue"].sum().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(6, 6))
colors = ["#2563eb", "#16a34a", "#f59e0b", "#dc2626", "#7c3aed"]
wedges, texts, autotexts = ax.pie(
    category_rev, labels=category_rev.index, autopct="%1.1f%%",
    startangle=90, colors=colors, pctdistance=0.8,
    wedgeprops=dict(width=0.4)
)
ax.set_title("Revenue Share by Category", fontsize=13, weight="bold")
fig.tight_layout()
fig.savefig("charts/category_share.png")
plt.close(fig)

# ------------------------------------------------------------------ #
# 4. Revenue by region
# ------------------------------------------------------------------ #
region_rev = df.groupby("region")["revenue"].sum().sort_values(ascending=False)

fig, ax = plt.subplots(figsize=(7, 4.5))
region_rev.plot(kind="bar", ax=ax, color="#0891b2")
ax.set_title("Revenue by Region", fontsize=13, weight="bold")
ax.set_ylabel("Revenue (Rs.)")
ax.set_xlabel("")
ax.tick_params(axis="x", rotation=0)
fig.tight_layout()
fig.savefig("charts/region_revenue.png")
plt.close(fig)

# ------------------------------------------------------------------ #
# 5. Customer value segmentation
# ------------------------------------------------------------------ #
customer_spend = df.groupby("customer_id")["revenue"].sum()
segment = pd.cut(
    customer_spend,
    bins=[0, 4000, 10000, float("inf")],
    labels=["Low Value", "Mid Value", "High Value"]
)
segment_counts = segment.value_counts().reindex(["High Value", "Mid Value", "Low Value"])

fig, ax = plt.subplots(figsize=(7, 4.5))
segment_counts.plot(kind="bar", ax=ax, color=["#16a34a", "#f59e0b", "#dc2626"])
ax.set_title("Customer Segmentation by Lifetime Spend", fontsize=13, weight="bold")
ax.set_ylabel("Number of Customers")
ax.set_xlabel("")
ax.tick_params(axis="x", rotation=0)
fig.tight_layout()
fig.savefig("charts/customer_segments.png")
plt.close(fig)

print("Saved 5 charts to charts/:")
print(" - monthly_revenue_trend.png")
print(" - top_products.png")
print(" - category_share.png")
print(" - region_revenue.png")
print(" - customer_segments.png")
