import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend

import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

conn = sqlite3.connect('C:/Users/Moe Lester/Desktop/Supply Chain Project/supply_chain.db')

#----------------------------------------------------------
# CHART 1: Late Delivery Rate by Shipping Mode
#----------------------------------------------------------

query = """
SELECT 
    "Shipping Mode",
    COUNT(*) as total_orders,
    SUM("Late_delivery_risk") as late_orders,
    ROUND(SUM("Late_delivery_risk") * 100.0 / COUNT(*), 2) as late_rate_pct
FROM orders
GROUP BY "Shipping Mode"
ORDER BY late_rate_pct DESC
"""

df = pd.read_sql(query, conn)

# Create figure
fig, ax = plt.subplots(figsize=(10, 6))

# Define colors: red for bad (>50%), green for acceptable (<50%)
colors = ['#e74c3c' if x > 50 else '#27ae60' for x in df['late_rate_pct']]

# Create horizontal bar chart
bars = ax.barh(df['Shipping Mode'], df['late_rate_pct'], color=colors)

# Add value labels on bars
for bar, pct in zip(bars, df['late_rate_pct']):
    ax.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2, 
            f'{pct}%', va='center', fontsize=12, fontweight='bold')

# Add a vertical line at 50% threshold
ax.axvline(x=50, color='gray', linestyle='--', linewidth=1, label='50% threshold')

# Formatting
ax.set_xlabel('Late Delivery Rate (%)', fontsize=12)
ax.set_title('Late Delivery Rate by Shipping Mode', fontsize=14, fontweight='bold')
ax.set_xlim(0, 110)
ax.invert_yaxis()  # Highest at top

# Remove top and right spines
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)


plt.tight_layout()
plt.savefig('C:/Users/Moe Lester/Desktop/Supply Chain Project/chart_late_rate_by_shipping_mode.png', dpi=300)
# Remove plt.show() - not needed with Agg backend

print("Chart saved: chart_late_rate_by_shipping_mode.png")

conn.close()