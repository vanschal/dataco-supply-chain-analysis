import pandas as pd
import sqlite3

conn = sqlite3.connect('C:/Users/Moe Lester/Desktop/Supply Chain Project/supply_chain.db')

print("="*60)
print("PHASE 2: DEEP-DIVE INVESTIGATION")
print("="*60)

#----------------------------------------------------------
# QUESTION 1: WHY ARE FIRST/SECOND CLASS LATE?
#----------------------------------------------------------
print("\n" + "="*60)
print("Q1: WHY ARE FIRST & SECOND CLASS LATE?")
print("="*60)

# 1a. Late rate by shipping mode × region
print("\n--- 1a. Shipping Mode × Region (Top 10 worst combos) ---")
q1a = """
SELECT 
    "Shipping Mode",
    "Order Region",
    COUNT(*) as total_orders,
    ROUND(SUM("Late_delivery_risk") * 100.0 / COUNT(*), 2) as late_rate_pct
FROM orders
GROUP BY "Shipping Mode", "Order Region"
HAVING COUNT(*) > 500
ORDER BY late_rate_pct DESC
LIMIT 10
"""
print(pd.read_sql(q1a, conn))

# 1b. Late rate by shipping mode × category
print("\n--- 1b. Shipping Mode × Category (First Class only) ---")
q1b = """
SELECT 
    "Shipping Mode",
    "Category Name",
    COUNT(*) as total_orders,
    ROUND(SUM("Late_delivery_risk") * 100.0 / COUNT(*), 2) as late_rate_pct
FROM orders
WHERE "Shipping Mode" = 'First Class'
GROUP BY "Shipping Mode", "Category Name"
HAVING COUNT(*) > 100
ORDER BY late_rate_pct DESC
LIMIT 10
"""
print(pd.read_sql(q1b, conn))

# 1c. Scheduled vs actual by shipping mode (detailed)
print("\n--- 1c. Delay Distribution by Shipping Mode ---")
q1c = """
SELECT 
    "Shipping Mode",
    "Days for shipment (scheduled)" as scheduled,
    "Days for shipping (real)" as actual,
    COUNT(*) as order_count,
    ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER (PARTITION BY "Shipping Mode"), 2) as pct_within_mode
FROM orders
GROUP BY "Shipping Mode", "Days for shipment (scheduled)", "Days for shipping (real)"
ORDER BY "Shipping Mode", order_count DESC
"""
print(pd.read_sql(q1c, conn))

# 1d. Is the problem getting worse over time?
print("\n--- 1d. Late Rate Trend by Shipping Mode (Quarterly) ---")
q1d = """
SELECT 
    SUBSTR("order date (DateOrders)", -4) as year,
    "Shipping Mode",
    COUNT(*) as total_orders,
    ROUND(SUM("Late_delivery_risk") * 100.0 / COUNT(*), 2) as late_rate_pct
FROM orders
GROUP BY year, "Shipping Mode"
ORDER BY year, "Shipping Mode"
"""
print(pd.read_sql(q1d, conn))

#----------------------------------------------------------
# QUESTION 2: FINANCIAL IMPACT OF FIXING SHIPPING
#----------------------------------------------------------
print("\n" + "="*60)
print("Q2: FINANCIAL IMPACT OF LATE DELIVERIES")
print("="*60)

# 2a. Profit gap: late vs on-time by shipping mode
print("\n--- 2a. Profit Impact by Shipping Mode ---")
q2a = """
SELECT 
    "Shipping Mode",
    CASE WHEN "Late_delivery_risk" = 1 THEN 'Late' ELSE 'On-Time' END as status,
    COUNT(*) as orders,
    ROUND(SUM("Order Profit Per Order"), 2) as total_profit,
    ROUND(AVG("Order Profit Per Order"), 2) as avg_profit
FROM orders
GROUP BY "Shipping Mode", status
ORDER BY "Shipping Mode", status
"""
print(pd.read_sql(q2a, conn))

# 2b. Total profit opportunity if we fix First/Second Class
print("\n--- 2b. Profit Opportunity Calculation ---")
q2b = """
SELECT 
    "Shipping Mode",
    COUNT(*) as total_orders,
    SUM("Late_delivery_risk") as late_orders,
    ROUND(SUM("Order Profit Per Order"), 2) as current_total_profit,
    ROUND(AVG(CASE WHEN "Late_delivery_risk" = 0 THEN "Order Profit Per Order" END), 2) as avg_profit_when_ontime,
    ROUND(AVG(CASE WHEN "Late_delivery_risk" = 1 THEN "Order Profit Per Order" END), 2) as avg_profit_when_late,
    ROUND(
        SUM("Late_delivery_risk") * 
        (AVG(CASE WHEN "Late_delivery_risk" = 0 THEN "Order Profit Per Order" END) - 
         AVG(CASE WHEN "Late_delivery_risk" = 1 THEN "Order Profit Per Order" END))
    , 2) as profit_opportunity
FROM orders
GROUP BY "Shipping Mode"
ORDER BY profit_opportunity DESC
"""
print(pd.read_sql(q2b, conn))

# 2c. Customer value at risk (high-value customers with high late rates)
print("\n--- 2c. Revenue at Risk from High-Value Customers ---")
q2c = """
SELECT 
    "Shipping Mode",
    COUNT(DISTINCT "Customer Id") as unique_customers,
    ROUND(SUM("Sales"), 2) as total_revenue,
    ROUND(AVG("Late_delivery_risk") * 100, 2) as late_rate_pct,
    ROUND(SUM("Sales") * AVG("Late_delivery_risk"), 2) as revenue_exposed_to_late
FROM orders
GROUP BY "Shipping Mode"
ORDER BY revenue_exposed_to_late DESC
"""
print(pd.read_sql(q2c, conn))

#----------------------------------------------------------
# QUESTION 3: SHOULD WE CAP DISCOUNTS AT 10%?
#----------------------------------------------------------
print("\n" + "="*60)
print("Q3: DISCOUNT CAP ANALYSIS")
print("="*60)

# 3a. Do high discounts drive repeat purchases?
print("\n--- 3a. Discount Tier vs Customer Loyalty ---")
q3a = """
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
print(pd.read_sql(q3a, conn))

# 3b. What products use high discounts?
print("\n--- 3b. High Discount Products ---")
q3b = """
SELECT 
    "Category Name",
    COUNT(*) as total_orders,
    ROUND(AVG("Order Item Discount Rate") * 100, 2) as avg_discount_pct,
    ROUND(SUM(CASE WHEN "Order Item Discount Rate" > 0.10 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) as pct_high_discount
FROM orders
GROUP BY "Category Name"
ORDER BY pct_high_discount DESC
LIMIT 15
"""
print(pd.read_sql(q3b, conn))

# 3c. Profit recovery if we cap at 10%
print("\n--- 3c. Profit Recovery from 10% Cap ---")
q3c = """
SELECT 
    CASE 
        WHEN "Order Item Discount Rate" <= 0.10 THEN 'Keep (0-10%)'
        ELSE 'Cap to 10% (currently 10%+)'
    END as discount_action,
    COUNT(*) as total_orders,
    ROUND(SUM("Sales"), 2) as total_sales,
    ROUND(SUM("Order Profit Per Order"), 2) as current_profit,
    ROUND(AVG("Order Profit Per Order"), 2) as avg_profit_per_order
FROM orders
GROUP BY discount_action
"""
print(pd.read_sql(q3c, conn))

# 3d. Estimate profit if high-discount orders had 10% discount profit levels
print("\n--- 3d. Estimated Profit Uplift from Cap ---")
q3d = """
SELECT 
    (SELECT ROUND(AVG("Order Profit Per Order"), 2) 
     FROM orders 
     WHERE "Order Item Discount Rate" > 0.05 AND "Order Item Discount Rate" <= 0.10) as benchmark_profit_6_10_pct,
    
    (SELECT COUNT(*) 
     FROM orders 
     WHERE "Order Item Discount Rate" > 0.10) as orders_above_10pct,
    
    (SELECT ROUND(AVG("Order Profit Per Order"), 2) 
     FROM orders 
     WHERE "Order Item Discount Rate" > 0.10) as current_profit_above_10pct,
    
    (SELECT ROUND(
        (SELECT AVG("Order Profit Per Order") FROM orders WHERE "Order Item Discount Rate" > 0.05 AND "Order Item Discount Rate" <= 0.10) -
        (SELECT AVG("Order Profit Per Order") FROM orders WHERE "Order Item Discount Rate" > 0.10)
    , 2)) as profit_gap_per_order,
    
    (SELECT ROUND(
        (SELECT COUNT(*) FROM orders WHERE "Order Item Discount Rate" > 0.10) *
        ((SELECT AVG("Order Profit Per Order") FROM orders WHERE "Order Item Discount Rate" > 0.05 AND "Order Item Discount Rate" <= 0.10) -
         (SELECT AVG("Order Profit Per Order") FROM orders WHERE "Order Item Discount Rate" > 0.10))
    , 2)) as total_profit_opportunity
"""
print(pd.read_sql(q3d, conn))

conn.close()

print("\n" + "="*60)
print("PHASE 2 INVESTIGATION COMPLETE")
print("="*60)