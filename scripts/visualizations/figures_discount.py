import pandas as pd
import sqlite3

pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

conn = sqlite3.connect('C:/Users/Moe Lester/Desktop/Supply Chain Project/supply_chain.db')

print("=== TABLE 1: Customer Loyalty ===")
q1 = """
SELECT 
    discount_tier,
    COUNT(DISTINCT customer_id) as unique_customers,
    ROUND(AVG(order_count), 2) as avg_orders_per_customer,
    ROUND(AVG(total_spent), 2) as avg_customer_value
FROM (
    SELECT 
        "Customer Id" as customer_id,
        CASE 
            WHEN AVG("Order Item Discount Rate") <= 0.10 THEN 'Low (0-10%)'
            ELSE 'High (10%+)'
        END as discount_tier,
        COUNT(*) as order_count,
        SUM("Sales") as total_spent
    FROM orders
    GROUP BY "Customer Id"
) customer_summary
GROUP BY discount_tier
"""
print(pd.read_sql(q1, conn).to_string())

print("")
print("=== TABLE 2: High Discount Products ===")
q2 = """
SELECT 
    "Category Name",
    COUNT(*) as total_orders,
    ROUND(AVG("Order Item Discount Rate") * 100, 2) as avg_discount_pct,
    ROUND(SUM(CASE WHEN "Order Item Discount Rate" > 0.10 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) as pct_high_discount
FROM orders
GROUP BY "Category Name"
ORDER BY pct_high_discount DESC
LIMIT 5
"""
print(pd.read_sql(q2, conn).to_string())

print("")
print("=== TABLE 3: Profit Recovery ===")
q3 = """
SELECT 
    CASE 
        WHEN "Order Item Discount Rate" <= 0.10 THEN 'Keep (0-10%)'
        ELSE 'Cap to 10%'
    END as discount_action,
    COUNT(*) as total_orders,
    ROUND(SUM("Sales"), 2) as total_sales,
    ROUND(SUM("Order Profit Per Order"), 2) as current_profit,
    ROUND(AVG("Order Profit Per Order"), 2) as avg_profit_per_order
FROM orders
GROUP BY discount_action
"""
print(pd.read_sql(q3, conn).to_string())

conn.close()