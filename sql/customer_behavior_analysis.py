import os
import sqlite3
import pandas as pd

# 1. Load clean CSV generated in Step 2
csv_path = r"N:\Ecommerce_Analytics\python\ecommerce_master_clean.csv"
report_path = r"N:\Ecommerce_Analytics\sql\sql_insights_report.txt"

df = pd.read_csv(csv_path)

# 2. Load into SQLite in-memory database
conn = sqlite3.connect(":memory:")
df.to_sql("ecommerce_master", conn, index=False, if_exists="replace")

queries = {
    "1. OVERVIEW & AVERAGE ORDER VALUE (AOV)": """
        SELECT
            COUNT(DISTINCT order_id) AS total_orders,
            COUNT(DISTINCT customer_unique_id) AS unique_customers,
            ROUND(SUM(total_amount), 2) AS total_revenue,
            ROUND(SUM(total_amount) / COUNT(DISTINCT order_id), 2) AS avg_order_value
        FROM ecommerce_master;
    """,
    "2. REPEAT CUSTOMERS VS ONE-TIME CUSTOMERS": """
        WITH customer_orders AS (
            SELECT
                customer_unique_id,
                COUNT(DISTINCT order_id) AS order_count,
                SUM(total_amount) AS customer_spend
            FROM ecommerce_master
            GROUP BY customer_unique_id
        )
        SELECT
            CASE WHEN order_count > 1 THEN 'Repeat Customer' ELSE 'One-Time Customer' END AS customer_type,
            COUNT(*) AS customers_count,
            ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (), 2) AS customer_pct,
            ROUND(SUM(customer_spend), 2) AS total_spend,
            ROUND(SUM(customer_spend) * 100.0 / SUM(SUM(customer_spend)) OVER (), 2) AS revenue_pct
        FROM customer_orders
        GROUP BY customer_type;
    """,
    "3. TOP 10 PRODUCT CATEGORIES BY REVENUE": """
        SELECT
            category,
            COUNT(DISTINCT order_id) AS orders_count,
            ROUND(SUM(total_amount), 2) AS revenue,
            ROUND(SUM(total_amount) / COUNT(DISTINCT order_id), 2) AS avg_order_val
        FROM ecommerce_master
        GROUP BY category
        ORDER BY revenue DESC
        LIMIT 10;
    """,
    "4. PURCHASE PATTERNS - TOP DAYS & HOURS": """
        SELECT
            day_of_week,
            order_hour,
            COUNT(DISTINCT order_id) AS orders_count,
            ROUND(SUM(total_amount), 2) AS revenue
        FROM ecommerce_master
        GROUP BY day_of_week, order_hour
        ORDER BY orders_count DESC
        LIMIT 10;
    """,
    "5. MONTHLY REVENUE TREND": """
        SELECT
            order_month,
            COUNT(DISTINCT order_id) AS orders_count,
            ROUND(SUM(total_amount), 2) AS revenue
        FROM ecommerce_master
        GROUP BY order_month
        ORDER BY order_month;
    """,
}

output_lines = []
for title, sql in queries.items():
    result = pd.read_sql(sql, conn)
    block = f"\n=== {title} ===\n{result.to_string(index=False)}\n"
    print(block)
    output_lines.append(block)

with open(report_path, "w", encoding="utf-8") as f:
    f.write("\n".join(output_lines))

print(f"\nSaved SQL report to: {report_path}")