import matplotlib
matplotlib.use('Agg')

import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

conn = sqlite3.connect('C:/Users/Moe Lester/Desktop/Supply Chain Project/supply_chain.db')

#----------------------------------------------------------
# FIGURE 2: High Discount Products by Category
#----------------------------------------------------------

query = """
SELECT 
    "Category Name",
    COUNT(*) as total_orders,
    ROUND(AVG("Order Item Discount Rate") * 100, 2) as avg_discount_pct,
    ROUND(SUM(CASE WHEN "Order Item Discount Rate" > 0.10 THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) as pct_high_discount
FROM orders
GROUP BY "Category Name"
ORDER BY pct_high_discount DESC
LIMIT 10
"""

df = pd.read_sql(query, conn)

fig, ax = plt.subplots(figsize=(12, 7))

# Horizontal bar chart
bars = ax.barh(df['Category Name'], df['pct_high_discount'], color='#e74c3c')

# Add value labels
for bar, pct in zip(bars, df['pct_high_discount']):
    ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2, 
            f'{pct}%', va='center', fontsize=11, fontweight='bold')

# Add vertical line at 50% to show majority threshold
ax.axvline(x=50, color='black', linestyle='--', linewidth=1.5, label='50% threshold')

# Formatting
ax.set_xlim(45, 60)
ax.set_xlabel('% of Orders with >10% Discount', fontsize=12)
ax.set_title('High Discount Concentration by Product Category\n(Evenly spread = company-wide policy issue)', fontsize=14, fontweight='bold')
ax.invert_yaxis()
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.legend(loc='lower right')

plt.tight_layout()
plt.savefig('C:/Users/Moe Lester/Desktop/Supply Chain Project/chart_high_discount_categories.png', dpi=300)
print("Chart saved: chart_high_discount_categories.png")

conn.close()