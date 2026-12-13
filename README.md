# E-Commerce Customer Behavior & Sales Analytics

End-to-end data analytics project analyzing the **Olist E-Commerce** retail dataset using **Python**, **SQL**, **Excel**, and **Power BI** to track revenue performance, customer retention, delivery SLA, and regional/category sales.

## Dashboard Preview
![Dashboard Preview](dashboard_preview.png)

## Key Metrics & Insights
- **Revenue & Growth:** Tracks total revenue, average order value (AOV), and yearly/period revenue trends (`total_amount`).
- **Customer Retention:** Segments customers into **Repeat Customer** vs. **One-Time Customer** (`Customer_Type`) to evaluate loyalty and post-purchase engagement.
- **Delivery SLA:** Monitors **On-Time Delivery** vs. **Late Delivery** (`Delivery_Status`) to highlight logistics bottlenecks impacting customer satisfaction.
- **Top Categories & States:** Identifies top-performing product categories (such as `health_beauty`, `watches_gifts`, `bed_bath_table`) and leading states (`SP`, `RJ`, `MG`).

## Core SQL & DAX Logic
### Customer Retention (`Customer_Type`)
```sql
SELECT
    customer_unique_id,
    CASE
        WHEN COUNT(DISTINCT order_id) > 1 THEN 'Repeat Customer'
        ELSE 'One-Time Customer'
    END AS Customer_Type
FROM orders_base
GROUP BY customer_unique_id;