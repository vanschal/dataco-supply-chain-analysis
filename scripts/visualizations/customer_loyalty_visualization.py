import matplotlib
matplotlib.use('Agg')

import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import numpy as np

conn = sqlite3.connect('C:/Users/Moe Lester/Desktop/Supply Chain Project/supply_chain.db')

#----------------------------------------------------------
# FIGURE 1: Customer Loyalty - High vs Low Discount
#----------------------------------------------------------

query = """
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

df = pd.read_sql(query, conn)

fig, ax = plt.subplots(figsize=(10, 6))

x = np.arange(len(df))
width = 0.5

colors = ['#27ae60', '#e74c3c']  # Green for low, red for high

bars = ax.bar(df['discount_tier'], df['avg_customer_value'], width, color=colors)

# Add value labels on bars
for bar, val in zip(bars, df['avg_customer_value']):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 20, 
            f'${val:,.2f}', ha='center', fontsize=14, fontweight='bold')

# Formatting
ax.set_ylabel('Average Customer Lifetime Value ($)', fontsize=12)
ax.set_title('Customer Value by Discount Tier\n(High discounts drive only marginal loyalty)', fontsize=14, fontweight='bold')
ax.set_ylim(1600, 1950)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)


plt.tight_layout()
plt.savefig('C:/Users/Moe Lester/Desktop/Supply Chain Project/chart_customer_loyalty.png', dpi=300)
print("Chart saved: chart_customer_loyalty.png")

conn.close()