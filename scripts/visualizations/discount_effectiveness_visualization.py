import matplotlib
matplotlib.use('Agg')

import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

conn = sqlite3.connect('C:/Users/Moe Lester/Desktop/Supply Chain Project/supply_chain.db')

#----------------------------------------------------------
# CHART 3: Discount Effectiveness - Profit vs Volume by Tier
#----------------------------------------------------------

query = """
SELECT 
    CASE 
        WHEN "Order Item Discount Rate" = 0 THEN '0%'
        WHEN "Order Item Discount Rate" <= 0.05 THEN '1-5%'
        WHEN "Order Item Discount Rate" <= 0.10 THEN '6-10%'
        WHEN "Order Item Discount Rate" <= 0.15 THEN '11-15%'
        WHEN "Order Item Discount Rate" <= 0.20 THEN '16-20%'
        ELSE '20%+'
    END as discount_tier,
    COUNT(*) as total_orders,
    ROUND(AVG("Order Profit Per Order"), 2) as avg_profit_per_order
FROM orders
GROUP BY discount_tier
ORDER BY 
    CASE discount_tier
        WHEN '0%' THEN 1
        WHEN '1-5%' THEN 2
        WHEN '6-10%' THEN 3
        WHEN '11-15%' THEN 4
        WHEN '16-20%' THEN 5
        WHEN '20%+' THEN 6
    END
"""

df = pd.read_sql(query, conn)

# Create figure with dual y-axes
fig, ax1 = plt.subplots(figsize=(12, 7))

# X-axis positions
x = range(len(df))
tiers = df['discount_tier'].tolist()

#----------------------------------------------------------
# BAR CHART: Order Volume (gray bars in background)
#----------------------------------------------------------

ax2 = ax1.twinx()
bars = ax2.bar(x, df['total_orders'], color="gray", label='Order Volume', width=0.6)
ax2.set_ylabel('Total Orders', fontsize=15, color='black')
ax2.tick_params(axis='y', labelcolor='black')
ax2.set_ylim(0, 50000)

# Add volume labels on bars
for i, (xi, vol) in enumerate(zip(x, df['total_orders'])):
    ax2.text(xi, vol + 1000, f'{vol:,}', ha='center', fontsize=12, color='black')

#----------------------------------------------------------
# LINE CHART: Average Profit (blue line in foreground)
#----------------------------------------------------------

line = ax1.plot(x, df['avg_profit_per_order'], color='blue', linewidth=3, 
                marker='o', markersize=10, label='Avg Profit/Order')

# Add profit labels on points
for i, (xi, profit) in enumerate(zip(x, df['avg_profit_per_order'])):
    ax1.text(xi, profit + 0.5, f'${profit:.2f}', ha='center', fontsize=11, fontweight='bold', color='blue')

ax1.set_ylabel('Average Profit per Order ($)', fontsize=15, color='blue')
ax1.tick_params(axis='y', labelcolor='blue')
ax1.set_ylim(15, 30)

#----------------------------------------------------------
# FORCE ax1 (line) to be in front of ax2 (bars)
#----------------------------------------------------------

ax1.set_zorder(ax2.get_zorder() + 1)
ax1.patch.set_visible(False)

#----------------------------------------------------------
# Formatting
#----------------------------------------------------------

ax1.set_xticks(x)
ax1.set_xticklabels(tiers, fontsize=11)
ax1.set_xlabel('Discount Tier', fontsize=12)
ax1.set_title('Discount Effectiveness:\nProfit Declines While Volume Stays Flat', fontsize=14, fontweight='bold')

# Add shaded "danger zone" for discounts > 10%
ax2.axvspan(2.5, 5.5, alpha=0.1, color='red', label='Danger Zone (>10%)')

# Add annotation
'''
ax1.annotate('Volume flat, but\nprofit drops $3.37', 
             xy=(4, 20.14), xytext=(4.5, 24),
             fontsize=11, fontweight='bold',
             arrowprops=dict(arrowstyle='->', color='black', lw=1.5),
             bbox=dict(boxstyle='round', facecolor='yellow', edgecolor='black', alpha=0.8))
'''
# Add insight box
'''
insight_text = "6-10% tier: 40,116 orders @ $23.51 profit\n16-20% tier: 40,116 orders @ $20.14 profit\n\nSame volume, $3.37 less profit per order"
ax1.text(0.02, 0.02, insight_text, transform=ax1.transAxes, fontsize=10,
         verticalalignment='bottom',
         bbox=dict(boxstyle='round', facecolor='#fff3cd', edgecolor='#ffc107'))
'''
# Combined legend
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper right', fontsize=11)

ax1.spines['top'].set_visible(False)

plt.tight_layout()
plt.savefig('C:/Users/Moe Lester/Desktop/Supply Chain Project/chart_discount_effectiveness.png', dpi=300)

print("Chart saved: chart_discount_effectiveness.png")

conn.close()