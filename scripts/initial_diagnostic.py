import pandas as pd
import sqlite3

conn = sqlite3.connect('C:/Users/Moe Lester/Desktop/Supply Chain Project/supply_chain.db')

print("="*60)
print("PHASE 1: DIAGNOSTIC ASSESSMENT")
print("="*60)

#----------------------------------------------------------
# 1. DELIVERY PERFORMANCE
#----------------------------------------------------------
print("\n" + "="*60)
print("1. DELIVERY PERFORMANCE")
print("="*60)

# 1.1 Late delivery rate by shipping mode
print("\n--- 1.1 Late Delivery Rate by Shipping Mode ---")
q1_1 = """
SELECT 
    "Shipping Mode",
    COUNT(*) as total_orders,
    SUM("Late_delivery_risk") as late_orders,
    ROUND(SUM("Late_delivery_risk") * 100.0 / COUNT(*), 2) as late_rate_pct
FROM orders
GROUP BY "Shipping Mode"
ORDER BY late_rate_pct DESC
"""
print(pd.read_sql(q1_1, conn))

# 1.2 Late delivery rate by region
print("\n--- 1.2 Late Delivery Rate by Region ---")
q1_2 = """
SELECT 
    "Order Region",
    COUNT(*) as total_orders,
    SUM("Late_delivery_risk") as late_orders,
    ROUND(SUM("Late_delivery_risk") * 100.0 / COUNT(*), 2) as late_rate_pct
FROM orders
GROUP BY "Order Region"
ORDER BY late_rate_pct DESC
"""
print(pd.read_sql(q1_2, conn))

# 1.3 Late delivery rate by product category
print("\n--- 1.3 Late Delivery Rate by Product Category ---")
q1_3 = """
SELECT 
    "Category Name",
    COUNT(*) as total_orders,
    SUM("Late_delivery_risk") as late_orders,
    ROUND(SUM("Late_delivery_risk") * 100.0 / COUNT(*), 2) as late_rate_pct
FROM orders
GROUP BY "Category Name"
ORDER BY late_rate_pct DESC
LIMIT 15
"""
print(pd.read_sql(q1_3, conn))

# 1.4 Late delivery rate by order quantity (binned)
print("\n--- 1.4 Late Delivery Rate by Order Quantity ---")
q1_4 = """
SELECT 
    CASE 
        WHEN "Order Item Quantity" = 1 THEN '1 unit'
        WHEN "Order Item Quantity" BETWEEN 2 AND 3 THEN '2-3 units'
        WHEN "Order Item Quantity" BETWEEN 4 AND 5 THEN '4-5 units'
        ELSE '6+ units'
    END as quantity_bucket,
    COUNT(*) as total_orders,
    SUM("Late_delivery_risk") as late_orders,
    ROUND(SUM("Late_delivery_risk") * 100.0 / COUNT(*), 2) as late_rate_pct
FROM orders
GROUP BY quantity_bucket
ORDER BY late_rate_pct DESC
"""
print(pd.read_sql(q1_4, conn))

# 1.5 Late delivery rate by month
print("\n--- 1.5 Late Delivery Rate by Month ---")
q1_5 = """
SELECT 
    SUBSTR("order date (DateOrders)", 1, 7) as month,
    COUNT(*) as total_orders,
    SUM("Late_delivery_risk") as late_orders,
    ROUND(SUM("Late_delivery_risk") * 100.0 / COUNT(*), 2) as late_rate_pct
FROM orders
GROUP BY month
ORDER BY month
LIMIT 24
"""
print(pd.read_sql(q1_5, conn))

#----------------------------------------------------------
# 2. PROFITABILITY
#----------------------------------------------------------
print("\n" + "="*60)
print("2. PROFITABILITY")
print("="*60)

# 2.1 Profit by product category
print("\n--- 2.1 Profit by Product Category ---")
q2_1 = """
SELECT 
    "Category Name",
    COUNT(*) as total_orders,
    ROUND(SUM("Order Profit Per Order"), 2) as total_profit,
    ROUND(AVG("Order Profit Per Order"), 2) as avg_profit_per_order,
    ROUND(SUM("Sales"), 2) as total_sales
FROM orders
GROUP BY "Category Name"
ORDER BY total_profit DESC
LIMIT 15
"""
print(pd.read_sql(q2_1, conn))

# 2.2 Profit by customer segment
print("\n--- 2.2 Profit by Customer Segment ---")
q2_2 = """
SELECT 
    "Customer Segment",
    COUNT(*) as total_orders,
    ROUND(SUM("Order Profit Per Order"), 2) as total_profit,
    ROUND(AVG("Order Profit Per Order"), 2) as avg_profit_per_order,
    ROUND(SUM("Sales"), 2) as total_sales
FROM orders
GROUP BY "Customer Segment"
ORDER BY total_profit DESC
"""
print(pd.read_sql(q2_2, conn))

# 2.3 Profit by region
print("\n--- 2.3 Profit by Region ---")
q2_3 = """
SELECT 
    "Order Region",
    COUNT(*) as total_orders,
    ROUND(SUM("Order Profit Per Order"), 2) as total_profit,
    ROUND(AVG("Order Profit Per Order"), 2) as avg_profit_per_order,
    ROUND(SUM("Sales"), 2) as total_sales
FROM orders
GROUP BY "Order Region"
ORDER BY total_profit DESC
"""
print(pd.read_sql(q2_3, conn))

# 2.4 Profit impact of late deliveries
print("\n--- 2.4 Profit Impact: Late vs On-Time ---")
q2_4 = """
SELECT 
    CASE WHEN "Late_delivery_risk" = 1 THEN 'Late' ELSE 'On-Time' END as delivery_status,
    COUNT(*) as total_orders,
    ROUND(SUM("Order Profit Per Order"), 2) as total_profit,
    ROUND(AVG("Order Profit Per Order"), 2) as avg_profit_per_order
FROM orders
GROUP BY delivery_status
"""
print(pd.read_sql(q2_4, conn))

#----------------------------------------------------------
# 3. CUSTOMER RISK
#----------------------------------------------------------
print("\n" + "="*60)
print("3. CUSTOMER RISK")
print("="*60)

# 3.1 Customer order frequency
print("\n--- 3.1 Customer Order Frequency ---")
q3_1 = """
SELECT 
    CASE 
        WHEN order_count = 1 THEN '1 order (one-time)'
        WHEN order_count BETWEEN 2 AND 3 THEN '2-3 orders'
        WHEN order_count BETWEEN 4 AND 5 THEN '4-5 orders'
        ELSE '6+ orders (loyal)'
    END as customer_type,
    COUNT(*) as num_customers,
    ROUND(AVG(total_spent), 2) as avg_total_spent,
    ROUND(AVG(avg_late_rate), 2) as avg_late_rate_pct
FROM (
    SELECT 
        "Customer Id",
        COUNT(*) as order_count,
        SUM("Sales") as total_spent,
        AVG("Late_delivery_risk") * 100 as avg_late_rate
    FROM orders
    GROUP BY "Customer Id"
) customer_summary
GROUP BY customer_type
ORDER BY num_customers DESC
"""
print(pd.read_sql(q3_1, conn))

# 3.2 High-value customer late delivery exposure
print("\n--- 3.2 High-Value Customer Late Delivery Exposure ---")
q3_2 = """
SELECT 
    CASE 
        WHEN total_spent >= 10000 THEN 'High Value (10K+)'
        WHEN total_spent >= 5000 THEN 'Medium Value (5K-10K)'
        WHEN total_spent >= 1000 THEN 'Low-Medium (1K-5K)'
        ELSE 'Low Value (<1K)'
    END as customer_value,
    COUNT(*) as num_customers,
    ROUND(AVG(avg_late_rate), 2) as avg_late_rate_pct,
    ROUND(SUM(total_spent), 2) as total_revenue
FROM (
    SELECT 
        "Customer Id",
        SUM("Sales") as total_spent,
        AVG("Late_delivery_risk") * 100 as avg_late_rate
    FROM orders
    GROUP BY "Customer Id"
) customer_summary
GROUP BY customer_value
ORDER BY total_revenue DESC
"""
print(pd.read_sql(q3_2, conn))

#----------------------------------------------------------
# 4. DISCOUNT EFFECTIVENESS
#----------------------------------------------------------
print("\n" + "="*60)
print("4. DISCOUNT EFFECTIVENESS")
print("="*60)

# 4.1 Profit by discount tier
print("\n--- 4.1 Profit by Discount Tier ---")
q4_1 = """
SELECT 
    CASE 
        WHEN "Order Item Discount Rate" = 0 THEN '0% (No discount)'
        WHEN "Order Item Discount Rate" <= 0.05 THEN '1-5%'
        WHEN "Order Item Discount Rate" <= 0.10 THEN '6-10%'
        WHEN "Order Item Discount Rate" <= 0.15 THEN '11-15%'
        WHEN "Order Item Discount Rate" <= 0.20 THEN '16-20%'
        ELSE '20%+'
    END as discount_tier,
    COUNT(*) as total_orders,
    ROUND(SUM("Sales"), 2) as total_sales,
    ROUND(SUM("Order Profit Per Order"), 2) as total_profit,
    ROUND(AVG("Order Profit Per Order"), 2) as avg_profit_per_order,
    ROUND(AVG("Order Item Profit Ratio") * 100, 2) as avg_profit_margin_pct
FROM orders
GROUP BY discount_tier
ORDER BY discount_tier
"""
print(pd.read_sql(q4_1, conn))

#----------------------------------------------------------
# 5. OPERATIONAL BOTTLENECKS
#----------------------------------------------------------
print("\n" + "="*60)
print("5. OPERATIONAL BOTTLENECKS")
print("="*60)

# 5.1 Scheduled vs actual shipping days
print("\n--- 5.1 Shipping Delay (Actual vs Scheduled) ---")
q5_1 = """
SELECT 
    "Shipping Mode",
    ROUND(AVG("Days for shipment (scheduled)"), 2) as avg_scheduled_days,
    ROUND(AVG("Days for shipping (real)"), 2) as avg_actual_days,
    ROUND(AVG("Days for shipping (real)" - "Days for shipment (scheduled)"), 2) as avg_delay_days,
    COUNT(*) as total_orders
FROM orders
GROUP BY "Shipping Mode"
ORDER BY avg_delay_days DESC
"""
print(pd.read_sql(q5_1, conn))

# 5.2 Delay distribution
print("\n--- 5.2 Delay Distribution ---")
q5_2 = """
SELECT 
    CASE 
        WHEN ("Days for shipping (real)" - "Days for shipment (scheduled)") < 0 THEN 'Early'
        WHEN ("Days for shipping (real)" - "Days for shipment (scheduled)") = 0 THEN 'On-Time'
        WHEN ("Days for shipping (real)" - "Days for shipment (scheduled)") BETWEEN 1 AND 2 THEN '1-2 days late'
        WHEN ("Days for shipping (real)" - "Days for shipment (scheduled)") BETWEEN 3 AND 5 THEN '3-5 days late'
        ELSE '5+ days late'
    END as delay_bucket,
    COUNT(*) as total_orders,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM orders), 2) as pct_of_orders
FROM orders
GROUP BY delay_bucket
ORDER BY pct_of_orders DESC
"""
print(pd.read_sql(q5_2, conn))

#----------------------------------------------------------
# 6. PRODUCT MIX
#----------------------------------------------------------
print("\n" + "="*60)
print("6. PRODUCT MIX")
print("="*60)

# 6.1 Top products by revenue
print("\n--- 6.1 Top 15 Products by Revenue ---")
q6_1 = """
SELECT 
    "Product Name",
    COUNT(*) as total_orders,
    ROUND(SUM("Sales"), 2) as total_revenue,
    ROUND(SUM("Order Profit Per Order"), 2) as total_profit,
    ROUND(AVG("Order Item Profit Ratio") * 100, 2) as avg_margin_pct
FROM orders
GROUP BY "Product Name"
ORDER BY total_revenue DESC
LIMIT 15
"""
print(pd.read_sql(q6_1, conn))

# 6.2 Worst products by profit
print("\n--- 6.2 Bottom 15 Products by Profit ---")
q6_2 = """
SELECT 
    "Product Name",
    COUNT(*) as total_orders,
    ROUND(SUM("Sales"), 2) as total_revenue,
    ROUND(SUM("Order Profit Per Order"), 2) as total_profit,
    ROUND(AVG("Order Item Profit Ratio") * 100, 2) as avg_margin_pct
FROM orders
GROUP BY "Product Name"
ORDER BY total_profit ASC
LIMIT 15
"""
print(pd.read_sql(q6_2, conn))

#----------------------------------------------------------
# SUMMARY STATS
#----------------------------------------------------------
print("\n" + "="*60)
print("SUMMARY STATS")
print("="*60)

summary = """
SELECT 
    COUNT(*) as total_orders,
    COUNT(DISTINCT "Customer Id") as unique_customers,
    COUNT(DISTINCT "Product Name") as unique_products,
    ROUND(SUM("Sales"), 2) as total_revenue,
    ROUND(SUM("Order Profit Per Order"), 2) as total_profit,
    ROUND(AVG("Late_delivery_risk") * 100, 2) as overall_late_rate_pct
FROM orders
"""
print(pd.read_sql(summary, conn))

conn.close()

print("\n" + "="*60)
print("DIAGNOSTIC COMPLETE")
print("="*60)