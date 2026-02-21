import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
import numpy as np

#----------------------------------------------------------
# FIGURE 2: Current vs Target Discount Distribution
#----------------------------------------------------------

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

#----------------------------------------------------------
# LEFT: Current State
#----------------------------------------------------------

current_tiers = ['0%', '1-5%', '6-10%', '11-15%', '16-20%', '20%+']
current_pct = [5.6, 22.2, 22.2, 16.7, 22.2, 11.1]  # Approximate percentages
current_colors = ['#27ae60', '#27ae60', '#27ae60', '#e74c3c', '#e74c3c', '#e74c3c']

bars1 = ax1.bar(current_tiers, current_pct, color=current_colors, edgecolor='black', linewidth=1.5)

# Add percentage labels
for bar, pct in zip(bars1, current_pct):
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, 
             f'{pct:.1f}%', ha='center', fontsize=10, fontweight='bold')

# Add danger zone
ax1.axvspan(2.5, 5.5, alpha=0.15, color='red')
ax1.text(4, 24, '50% of orders\nin danger zone', ha='center', fontsize=11, 
         fontweight='bold', color='#e74c3c')

# Add horizontal line at 50% mark
ax1.axhline(y=50, color='gray', linestyle='--', alpha=0)

ax1.set_ylabel('% of Total Orders', fontsize=12)
ax1.set_xlabel('Discount Tier', fontsize=12)
ax1.set_title('CURRENT STATE', fontsize=14, fontweight='bold')
ax1.set_ylim(0, 30)
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)


#----------------------------------------------------------
# RIGHT: Target State (6 months)
#----------------------------------------------------------

target_tiers = ['0%', '1-5%', '6-10%', '11-15%', '16-20%', '20%+']
target_pct = [10, 30, 35, 15, 7, 3]  # Target distribution
target_colors = ['#27ae60', '#27ae60', '#27ae60', '#f39c12', '#f39c12', '#e74c3c']

bars2 = ax2.bar(target_tiers, target_pct, color=target_colors, edgecolor='black', linewidth=1.5)

# Add percentage labels
for bar, pct in zip(bars2, target_pct):
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, 
             f'{pct:.0f}%', ha='center', fontsize=10, fontweight='bold')

# Add safe zone
ax2.axvspan(-0.5, 2.5, alpha=0.15, color='green')
ax2.text(1, 37, '75% of orders\nin safe zone', ha='center', fontsize=11, 
         fontweight='bold', color='#27ae60')

ax2.set_ylabel('% of Total Orders', fontsize=12)
ax2.set_xlabel('Discount Tier', fontsize=12)
ax2.set_title('TARGET STATE (6 months)', fontsize=14, fontweight='bold')
ax2.set_ylim(0, 45)
ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)


# Legend
from matplotlib.patches import Patch
legend_elements = [
    Patch(facecolor='#27ae60', edgecolor='black', label='No approval (0-10%)'),
    Patch(facecolor='#f39c12', edgecolor='black', label='Approval required (11-20%)'),
    Patch(facecolor='#e74c3c', edgecolor='black', label='Prohibited (20%+)')
]
ax2.legend(handles=legend_elements, loc='upper right', fontsize=9)

# Bottom insight
fig.text(0.5, 0.01, 
         'Shift from 50% → 25% in high-discount tiers = ~$150-200K annual profit recovery',
         ha='center', fontsize=9, fontweight='bold',
         bbox=dict(boxstyle='round', facecolor='#d5f5e3', edgecolor='#27ae60'))

plt.tight_layout()
plt.subplots_adjust(bottom=0.12)
plt.savefig('C:/Users/Moe Lester/Desktop/Supply Chain Project/chart_discount_distribution_target.png', dpi=300)
print("Chart saved: chart_discount_distribution_target.png")