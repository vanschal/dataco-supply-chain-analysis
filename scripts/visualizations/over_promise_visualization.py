import matplotlib
matplotlib.use('Agg')

import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import numpy as np

conn = sqlite3.connect('C:/Users/Moe Lester/Desktop/Supply Chain Project/supply_chain.db')

#----------------------------------------------------------
# CHART 4: Regional Analysis - Late Rate by Region (First Class)
#----------------------------------------------------------

query_regional = """
SELECT 
    "Order Region",
    COUNT(*) as total_orders,
    ROUND(SUM("Late_delivery_risk") * 100.0 / COUNT(*), 2) as late_rate_pct
FROM orders
WHERE "Shipping Mode" = 'First Class'
GROUP BY "Order Region"
HAVING COUNT(*) > 500
ORDER BY late_rate_pct DESC
LIMIT 10
"""

df_regional = pd.read_sql(query_regional, conn)

fig, ax = plt.subplots(figsize=(12, 6))

# Horizontal bar chart
bars = ax.barh(df_regional['Order Region'], df_regional['late_rate_pct'], color='#e74c3c')

# Add value labels
for bar, pct in zip(bars, df_regional['late_rate_pct']):
    ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2, 
            f'{pct}%', va='center', fontsize=10, fontweight='bold')

# Add vertical line at 95% to show consistency
ax.axvline(x=95, color='black', linestyle='--', linewidth=1.5, label='95% threshold')

# Formatting
ax.set_xlim(90, 100)
ax.set_xlabel('Late Delivery Rate (%)', fontsize=12)
ax.set_title('First Class Late Rate by Region\n(All regions consistently 95-97% late)', fontsize=14, fontweight='bold')
ax.invert_yaxis()
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.legend(loc='lower right')

# Add insight box
insight_text = "Variance across regions: only ~2%\nConclusion: Not a regional problem"
ax.text(0.02, 0.02, insight_text, transform=ax.transAxes, fontsize=10,
        verticalalignment='bottom',
        bbox=dict(boxstyle='round', facecolor='#fff3cd', edgecolor='#ffc107'))

plt.tight_layout()
plt.savefig('C:/Users/Moe Lester/Desktop/Supply Chain Project/chart_regional_analysis.png', dpi=300)
print("Chart saved: chart_regional_analysis.png")

#----------------------------------------------------------
# CHART 5: Product Category Analysis - Late Rate by Category (First Class)
#----------------------------------------------------------

query_category = """
SELECT 
    "Category Name",
    COUNT(*) as total_orders,
    ROUND(SUM("Late_delivery_risk") * 100.0 / COUNT(*), 2) as late_rate_pct
FROM orders
WHERE "Shipping Mode" = 'First Class'
GROUP BY "Category Name"
HAVING COUNT(*) > 100
ORDER BY late_rate_pct DESC
LIMIT 10
"""

df_category = pd.read_sql(query_category, conn)

fig, ax = plt.subplots(figsize=(12, 6))

# Horizontal bar chart
bars = ax.barh(df_category['Category Name'], df_category['late_rate_pct'], color='#e74c3c')

# Add value labels
for bar, pct in zip(bars, df_category['late_rate_pct']):
    ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2, 
            f'{pct}%', va='center', fontsize=10, fontweight='bold')

# Add vertical line at 95%
ax.axvline(x=95, color='black', linestyle='--', linewidth=1.5, label='95% threshold')

# Formatting
ax.set_xlim(90, 100)
ax.set_xlabel('Late Delivery Rate (%)', fontsize=12)
ax.set_title('First Class Late Rate by Product Category\n(All categories consistently 95-98% late)', fontsize=14, fontweight='bold')
ax.invert_yaxis()
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.legend(loc='lower right')

# Add insight box
insight_text = "Across items: comparable late rate\nConclusion: Not a product problem"
ax.text(0.02, 0.02, insight_text, transform=ax.transAxes, fontsize=10,
        verticalalignment='bottom',
        bbox=dict(boxstyle='round', facecolor='#fff3cd', edgecolor='#ffc107'))

plt.tight_layout()
plt.savefig('C:/Users/Moe Lester/Desktop/Supply Chain Project/chart_category_analysis.png', dpi=300)
print("Chart saved: chart_category_analysis.png")

#----------------------------------------------------------
# CHART 6: Promise Analysis - Scheduled vs Actual Delivery
#----------------------------------------------------------

query_promise = """
SELECT 
    "Shipping Mode",
    ROUND(AVG("Days for shipment (scheduled)"), 2) as avg_scheduled,
    ROUND(AVG("Days for shipping (real)"), 2) as avg_actual
FROM orders
GROUP BY "Shipping Mode"
ORDER BY avg_scheduled
"""

df_promise = pd.read_sql(query_promise, conn)

fig, ax = plt.subplots(figsize=(10, 6))

x = np.arange(len(df_promise))
width = 0.35

# Grouped bar chart
bars1 = ax.bar(x - width/2, df_promise['avg_scheduled'], width, label='Promised (Days)', color='#27ae60')
bars2 = ax.bar(x + width/2, df_promise['avg_actual'], width, label='Actual (Days)', color='#e74c3c')

# Add value labels
for bar in bars1:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1, 
            f'{bar.get_height():.1f}', ha='center', fontsize=11, fontweight='bold', color='#27ae60')

for bar in bars2:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1, 
            f'{bar.get_height():.1f}', ha='center', fontsize=11, fontweight='bold', color='#e74c3c')

# Formatting
ax.set_xticks(x)
ax.set_xticklabels(df_promise['Shipping Mode'], fontsize=11)
ax.set_ylabel('Days', fontsize=12)
ax.set_title('Promised vs Actual Delivery Time\n(First & Second Class consistently miss targets)', fontsize=14, fontweight='bold')
ax.legend(loc='upper left', fontsize=12)
ax.set_ylim(0, 5.5)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# Add annotations for gaps
ax.annotate('+1 day', xy=(2.5, 2), xytext=(0.5, 2.8),
            fontsize=11, fontweight='bold',)

ax.annotate('+2 days', xy=(3.5, 4), xytext=(1.5, 4.5),
            fontsize=11, fontweight='bold',)

ax.annotate('On target!', xy=(3.7, 4), xytext=(3.3, 4.8),
            fontsize=11, fontweight='bold', color='#27ae60')

# Add insight box
insight_text = "Standard Class hits target perfectly\nFirst/Second Class promises are unrealistic"
ax.text(0.98, 0.02, insight_text, transform=ax.transAxes, fontsize=10,
        ha='right', verticalalignment='bottom',
        bbox=dict(boxstyle='round', facecolor='#fff3cd', edgecolor='#ffc107'))

plt.tight_layout()
plt.savefig('C:/Users/Moe Lester/Desktop/Supply Chain Project/chart_promise_analysis.png', dpi=300)
print("Chart saved: chart_promise_analysis.png")

conn.close()

print("\nAll further analysis charts saved.")