import matplotlib
matplotlib.use('Agg')

import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

conn = sqlite3.connect('C:/Users/Moe Lester/Desktop/Supply Chain Project/supply_chain.db')

#----------------------------------------------------------
# FIGURE 3: Profit Recovery - Overlapping Bars
#----------------------------------------------------------

query = """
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

df = pd.read_sql(query, conn)

# Extract values
keep_profit = df[df['discount_action'] == 'Keep (0-10%)']['avg_profit_per_order'].values[0]
cap_profit = df[df['discount_action'] == 'Cap to 10% (currently 10%+)']['avg_profit_per_order'].values[0]
cap_orders = df[df['discount_action'] == 'Cap to 10% (currently 10%+)']['total_orders'].values[0]
profit_gap = keep_profit - cap_profit
total_opportunity = cap_orders * profit_gap

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7), gridspec_kw={'width_ratios': [1.5, 1]})

#----------------------------------------------------------
# LEFT: Overlapping Bars
#----------------------------------------------------------

bar_width = 0.5
x_position = 0.5

# Draw green bar (Keep 0-10%) first - this is the "target"
ax1.bar(x_position, keep_profit, width=bar_width, color='#27ae60', 
        label=f'Keep (0-10%): ${keep_profit:.2f}', edgecolor='black', linewidth=1.5)

# Draw red bar (Cap 10%+) overlapping
ax1.bar(x_position, cap_profit, width=bar_width, color='#e74c3c', 
        label=f'Cap (10%+): ${cap_profit:.2f}', edgecolor='black', linewidth=1.5)

# Add arrow highlighting the gap
ax1.annotate('', 
             xy=(x_position + bar_width/2 + 0.05, cap_profit),
             xytext=(x_position + bar_width/2 + 0.05, keep_profit),
             arrowprops=dict(arrowstyle='<->', color='black', lw=2.5))

# Add gap label
ax1.text(x_position + bar_width/2 + 0.15, (keep_profit + cap_profit) / 2, 
         f'${profit_gap:.2f}\ngap', fontsize=14, fontweight='bold', va='center')

# Add value labels
ax1.text(x_position, keep_profit + 0.3, f'${keep_profit:.2f}', 
         ha='center', fontsize=14, fontweight='bold', color='#27ae60')
ax1.text(x_position, cap_profit - 0.8, f'${cap_profit:.2f}', 
         ha='center', fontsize=14, fontweight='bold', color='white')

# Formatting
ax1.set_xlim(0, 1.5)
ax1.set_ylim(15, 28)
ax1.set_ylabel('Average Profit per Order ($)', fontsize=12)
ax1.set_title('Profit per Order:\nLow Discount vs High Discount Tiers', fontsize=14, fontweight='bold')
ax1.set_xticks([])
ax1.legend(loc='upper left', fontsize=12)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)
ax1.spines['bottom'].set_visible(False)

# Force correct layering
ax1.set_zorder(1)

#----------------------------------------------------------
# RIGHT: Calculation Box
#----------------------------------------------------------

ax2.axis('off')

calc_text = f"""
    PROFIT RECOVERY CALCULATION
    ─────────────────────────────────

    Orders with >10% discount:
    {cap_orders:,}

    × Profit gap per order:
    ${profit_gap:.2f}

    ─────────────────────────────────

    = Total Profit Opportunity:
    ${total_opportunity:,.0f}
    
    ─────────────────────────────────
    
    This is profit that could be 
    recovered by capping discounts
    at 10%.
"""

ax2.text(0.1, 0.5, calc_text, fontsize=14, fontfamily='monospace',
         verticalalignment='center', transform=ax2.transAxes,
         bbox=dict(boxstyle='round,pad=1', facecolor='#f8f9fa', edgecolor='#343a40', linewidth=2))

plt.tight_layout()
plt.savefig('C:/Users/Moe Lester/Desktop/Supply Chain Project/chart_profit_recovery_discount.png', dpi=300)
print("Chart saved: chart_profit_recovery_discount.png")

conn.close()