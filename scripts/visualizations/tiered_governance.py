import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

#----------------------------------------------------------
# FIGURE 1: Tiered Discount Governance Visual
#----------------------------------------------------------

fig, ax = plt.subplots(figsize=(12, 6))
ax.axis('off')

# Define tiers
tiers = [
    {'range': '0-10%', 'policy': 'Default Maximum', 'color': '#27ae60', 'width': 0.25},
    {'range': '11-15%', 'policy': 'Manager Approval', 'color': '#f39c12', 'width': 0.25},
    {'range': '16-20%', 'policy': 'Director Approval', 'color': '#e67e22', 'width': 0.25},
    {'range': '20%+', 'policy': 'Prohibited', 'color': '#e74c3c', 'width': 0.25},
]

# Draw horizontal bar segments
y_pos = 0.5
x_start = 0.05
bar_height = 0.15

for i, tier in enumerate(tiers):
    rect = mpatches.FancyBboxPatch(
        (x_start + i * tier['width'], y_pos), 
        tier['width'] - 0.01, 
        bar_height,
        boxstyle="round,pad=0.01",
        facecolor=tier['color'],
        edgecolor='black',
        linewidth=2
    )
    ax.add_patch(rect)
    
    # Add tier label
    ax.text(x_start + i * tier['width'] + tier['width']/2, y_pos + bar_height + 0.05, 
            tier['range'], ha='center', fontsize=14, fontweight='bold')
    
    # Add policy label
    ax.text(x_start + i * tier['width'] + tier['width']/2, y_pos + bar_height/2, 
            tier['policy'], ha='center', va='center', fontsize=11, fontweight='bold', color='white')


# Add use case boxes below
use_cases = [
    'Standard promos\nCart abandonment\nSeasonal sales',
    'High-value retention\nBulk orders\nCompetitive matching',
    'Win-back campaigns\nLapsed customers\nStrategic accounts',
    'End-of-season\nclearance ONLY'
]

for i, use_case in enumerate(use_cases):
    ax.text(x_start + i * 0.25 + 0.125, y_pos - 0.10, use_case, 
            ha='center', va='top', fontsize=11,
            bbox=dict(boxstyle='round', facecolor='#f8f9fa', edgecolor='#dee2e6'))

# Title
ax.set_title('Tiered Discount Governance Framework', fontsize=16, fontweight='bold', pad=20)

# Set limits
ax.set_xlim(0, 1)
ax.set_ylim(0.1, 0.85)

plt.tight_layout()
plt.savefig('C:/Users/Moe Lester/Desktop/Supply Chain Project/chart_discount_governance.png', dpi=300)
print("Chart saved: chart_discount_governance.png")