import matplotlib.pyplot as plt
import pandas as pd

# Core structural macro data matrix
data = {
    'Year': ['FY13', 'FY14', 'FY15', 'FY16', 'FY17', 'FY18', 'FY19', 
             'FY20', 'FY21', 'FY22', 'FY23', 'FY24', 'FY25', 'FY26'],
    'Workforce': [2.96, 3.27, 3.49, 3.69, 3.86, 3.97, 4.14, 
                  4.36, 4.47, 5.10, 5.40, 5.69, 5.82, 5.95],
    'Freshers': [0.230, 0.260, 0.240, 0.200, 0.160, 0.140, 0.180, 
                 0.200, 0.150, 0.380, 0.280, 0.150, 0.155, 0.135],
    # Derived Permanent Exits using the structural formula
    'Permanent_Exits': [0.020, 0.020, 0.030, 0.040, 0.030, 0.030, 0.050, 
                        0.060, 0.040, -0.250, 0.010, 0.140, 0.165, 0.175]
}

df = pd.DataFrame(data)

# FIXED LINE 21: Added index [0] to fetch the first element's float value
intervals = len(df['Year']) - 1
cagr_pct = ((df['Workforce'].iloc[-1] / df['Workforce'].iloc[0]) ** (1 / intervals) - 1) * 100

# Setup Visualization Canvas
fig, ax1 = plt.subplots(figsize=(13, 7.5))

# Primary Graph: Total Macro Industry Scale
line = ax1.plot(df['Year'], df['Workforce'], color='#2c3e50', marker='o', linewidth=3.5,
                label=f'Total IT Workforce Line (CAGR: {cagr_pct:.2f}%)')
ax1.set_ylabel('Total Industry Workforce (Millions)', fontsize=12, fontweight='bold', color='#2c3e50')
ax1.set_ylim(2.0, 7.0)
ax1.grid(True, linestyle='--', alpha=0.4)

# Data point overlays for absolute workforce metric
for i, val in enumerate(df['Workforce']):
    ax1.annotate(f"{val}M", (df['Year'].iloc[i], df['Workforce'].iloc[i]), textcoords="offset points",
                 xytext=(0, 12), ha='center', fontweight='bold', color='#2c3e50', fontsize=9)

# Secondary Graph System: Absolute Talent Inflow vs Permanent Structural Exit
ax2 = ax1.twinx()
width = 0.3

# Side-by-side grouped bars for micro comparison
rects1 = ax2.bar(df.index - width/2, df['Freshers'], width, color='#2980b9', alpha=0.7, label='New Fresher Inflow')
rects2 = ax2.bar(df.index + width/2, df['Permanent_Exits'], width, color='#e74c3c', alpha=0.7, label='Permanent Industry Exits')

ax2.set_ylabel('Annual Talent Movement Flows (Millions)', fontsize=12, fontweight='bold', color='#2980b9')
ax2.set_ylim(-0.4, 0.5)
ax2.axhline(0, color='black', linewidth=0.8, linestyle='-')

# Chart Formatting & Dynamic Legend Compilation
plt.title("Macro Dynamics of India's IT Workforce: Entry Pipelines vs. True Industry Attrition", 
          fontsize=14, fontweight='bold', pad=25)
plt.xticks(df.index, df['Year'])

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='upper left', frameon=True, facecolor='#f8f9fa')

plt.tight_layout()
plt.show()

