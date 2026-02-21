import matplotlib
matplotlib.use('Agg')

import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

conn = sqlite3.connect('C:/Users/Moe Lester/Desktop/Supply Chain Project/supply_chain.db')

#----------------------------------------------------------
# CHART 2: Overlapping Bars - Profit Gap Visualization
#----------------------------------------------------------

query = """
SELECT 
    CASE WHEN "Late_delivery_risk" = 1 THEN 'Late' ELSE 'On-Time' END as delivery_status,
    COUNT(*) as total_orders,
    ROUND(SUM("Order Profit Per Order"), 2) as total_profit,
    ROUND(AVG("Order Profit Per Order"), 2) as avg_profit_per_order
FROM orders
GROUP BY delivery_status
"""

df = pd.read_sql(query, conn)

# Extract values
on_time_profit = df[df['delivery_status'] == 'On-Time']['avg_profit_per_order'].values[0]
late_profit = df[df['delivery_status'] == 'Late']['avg_profit_per_order'].values[0]
late_orders = df[df['delivery_status'] == 'Late']['total_orders'].values[0]
profit_gap = on_time_profit - late_profit
total_loss = late_orders * profit_gap

# Create figure with two sections: chart on left, calculation box on right
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7), gridspec_kw={'width_ratios': [1.5, 1]})

#----------------------------------------------------------
# LEFT: Overlapping Bars
#----------------------------------------------------------

bar_width = 0.5
x_position = 0.5

# Draw green bar (On-Time) first - this is the taller "target" bar
ax1.bar(x_position, on_time_profit, width=bar_width, color='#27ae60', 
        label=f'On-Time: ${on_time_profit:.2f}', edgecolor='black', linewidth=1.5)

# Draw red bar (Late) overlapping
ax1.bar(x_position, late_profit, width=bar_width, color='#e74c3c', 
        label=f'Late: ${late_profit:.2f}', edgecolor='black', linewidth=1.5)

# Add arrow highlighting the gap
ax1.annotate('', 
             xy=(x_position + bar_width/2 + 0.05, late_profit),      # Arrow bottom
             xytext=(x_position + bar_width/2 + 0.05, on_time_profit), # Arrow top
             arrowprops=dict(arrowstyle='<->', color='black', lw=2.5))

# Add gap label
ax1.text(x_position + bar_width/2 + 0.15, (on_time_profit + late_profit) / 2, 
         f'-${profit_gap:.2f} per order', fontsize=16, fontweight='bold', va='center')

# Add value labels on bars
ax1.text(x_position, on_time_profit + 0.3, f'${on_time_profit:.2f}', 
         ha='center', fontsize=14, fontweight='bold', color='#27ae60')
ax1.text(x_position, late_profit - 0.8, f'${late_profit:.2f}', 
         ha='center', fontsize=14, fontweight='bold', color='white')

# Formatting
ax1.set_xlim(0, 1.5)
ax1.set_ylim(20, 26)
ax1.set_ylabel('Average Profit per Order ($)', fontsize=12)
ax1.set_title('Profit per Order:\nLate vs On-Time Deliveries', fontsize=14, fontweight='bold')
ax1.set_xticks([])
ax1.legend(loc='upper left', fontsize=16)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)
ax1.spines['bottom'].set_visible(False)

#----------------------------------------------------------
# RIGHT: Calculation Box
#----------------------------------------------------------

ax2.axis('off')

calc_text = f"""
    PROFIT LOSS CALCULATION
    ─────────────────────────────────

    Late Orders:
    {late_orders:,}

    × Profit Gap per Order:
    ${profit_gap:.2f}

    ─────────────────────────────────

    = Total Profit Loss:
    ${total_loss:,.0f}
"""

ax2.text(0.1, 0.5, calc_text, fontsize=14, fontfamily='monospace',
         verticalalignment='center', transform=ax2.transAxes,
         bbox=dict(boxstyle='round,pad=1', facecolor='#f8f9fa', edgecolor='#343a40', linewidth=2))

plt.tight_layout()
plt.savefig('C:/Users/Moe Lester/Desktop/Supply Chain Project/chart_financial_impact.png', dpi=300)

print("Chart saved: chart_financial_impact.png")

conn.close()