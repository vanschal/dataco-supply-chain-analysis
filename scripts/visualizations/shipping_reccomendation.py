import matplotlib
matplotlib.use('Agg')

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

#----------------------------------------------------------
# FIGURE: Shipping Mode Restructuring - Current vs Proposed
#----------------------------------------------------------

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

#----------------------------------------------------------
# LEFT: Current State - Promised vs Actual
#----------------------------------------------------------

shipping_modes = ['First Class', 'Second Class', 'Same Day', 'Standard Class']
promised = [1, 2, 0, 4]
actual = [2, 4, 0.5, 4]

x = np.arange(len(shipping_modes))
width = 0.35

bars1 = ax1.bar(x - width/2, promised, width, label='Promised (Days)', color='#27ae60')
bars2 = ax1.bar(x + width/2, actual, width, label='Actual (Days)', color='#e74c3c')

# Add value labels
for bar in bars1:
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2, height + 0.1, f'{height:.0f}', 
             ha='center', fontsize=11, fontweight='bold', color='#27ae60')

for bar in bars2:
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2, height + 0.1, f'{height:.1f}' if height == 0.5 else f'{height:.0f}', 
             ha='center', fontsize=11, fontweight='bold', color='#e74c3c')

# Add late rate annotations
late_rates = ['95% late', '77% late', 'Aligned', 'Aligned']
for i, (xi, rate) in enumerate(zip(x, late_rates)):
    color = '#e74c3c' if i < 2 else '#27ae60'
    ax1.text(xi, -0.6, rate, ha='center', fontsize=10, fontweight='bold', color=color)

ax1.set_xticks(x)
ax1.set_xticklabels(shipping_modes, fontsize=11)
ax1.set_ylabel('Days', fontsize=12)
ax1.set_title('CURRENT STATE\nPromised vs Actual Delivery', fontsize=14, fontweight='bold')
ax1.legend(loc='upper left', fontsize=11)
ax1.set_ylim(-1, 5.5)
ax1.axhline(y=0, color='black', linewidth=0.5)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)

#----------------------------------------------------------
# RIGHT: Proposed State - Aligned Promises
#----------------------------------------------------------

proposed_modes = ['Priority\n(was Second Class)', 'Same Day', 'Standard Class']
proposed_promised = [4, 0, 4]
proposed_actual = [4, 0.5, 4]
proposed_status = ['✓ Aligned', '✓ Aligned', '✓ Aligned']

x2 = np.arange(len(proposed_modes))

bars3 = ax2.bar(x2 - width/2, proposed_promised, width, label='Promised (Days)', color='#27ae60')
bars4 = ax2.bar(x2 + width/2, proposed_actual, width, label='Actual (Days)', color='#3498db')

# Add value labels
for bar in bars3:
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2, height + 0.1, f'{height:.0f}', 
             ha='center', fontsize=11, fontweight='bold', color='#27ae60')

for bar in bars4:
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2, height + 0.1, f'{height:.1f}' if height == 0.5 else f'{height:.0f}', 
             ha='center', fontsize=11, fontweight='bold', color='#3498db')

# Add status annotations
for i, (xi, status) in enumerate(zip(x2, proposed_status)):
    ax2.text(xi, -0.6, status, ha='center', fontsize=11, fontweight='bold', color='#27ae60')

# Add "REMOVED" annotation for First Class
ax2.annotate('First Class\nREMOVED', xy=(-0.7, 2.5), fontsize=12, fontweight='bold', 
             color='#e74c3c', ha='center',
             bbox=dict(boxstyle='round', facecolor='#fadbd8', edgecolor='#e74c3c'))

ax2.set_xticks(x2)
ax2.set_xticklabels(proposed_modes, fontsize=11)
ax2.set_ylabel('Days', fontsize=12)
ax2.set_title('PROPOSED STATE\nAligned Delivery Promises', fontsize=14, fontweight='bold')
ax2.legend(loc='upper left', fontsize=11)
ax2.set_ylim(-1, 5.5)
ax2.set_xlim(-1, 2.5)
ax2.axhline(y=0, color='black', linewidth=0.5)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

# Add overall insight box
fig.text(0.5, 0.02, 'Result: Eliminate false expectations → Target <40% late rate across all tiers → Protect $20M revenue from churn', 
         ha='center', fontsize=11, fontweight='bold',
         bbox=dict(boxstyle='round', facecolor='#d5f5e3', edgecolor='#27ae60'))

plt.tight_layout()
plt.subplots_adjust(bottom=0.12)
plt.savefig('C:/Users/Moe Lester/Desktop/Supply Chain Project/chart_shipping_restructure.png', dpi=300)
print("Chart saved: chart_shipping_restructure.png")