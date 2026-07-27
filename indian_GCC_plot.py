import matplotlib.pyplot as plt
import pandas as pd

# Data Compilation (Estimates based on NASSCOM/Zinnov/TeamLease Reports)
data = {
    'Year': ['FY15', 'FY16', 'FY17', 'FY18', 'FY19', 'FY20', 'FY21', 
             'FY22', 'FY23', 'FY24', 'FY25', 'FY26'],
    'Workforce': [0.75, 0.82, 0.90, 0.98, 1.07, 1.15, 1.25, 
                  1.45, 1.66, 1.90, 2.15, 2.40],
    'Fresher_Hires': [0.015, 0.020, 0.025, 0.030, 0.035, 0.040, 0.045, 
                      0.075, 0.085, 0.095, 0.133, 0.155],
    # Derived: Lateral = (Net_Add + Attrition) - Fresher
    'Lateral_Hires': [0.10, 0.11, 0.11, 0.12, 0.13, 0.14, 0.12, 
                      0.35, 0.35, 0.34, 0.28, 0.27], 
    'Attrition_Exits': [-0.11, -0.12, -0.13, -0.13, -0.14, -0.16, -0.12, 
                        -0.30, -0.32, -0.25, -0.27, -0.29] # Negative for plotting
}

df = pd.DataFrame(data)

# FIXED LINE 23: Added [0] index to fetch the starting element's float value
intervals = len(df['Year']) - 1  # 11 growth intervals
cagr = ((df['Workforce'].iloc[-1] / df['Workforce'].iloc[0]) ** (1 / intervals) - 1) * 100

# Plot Configuration
fig, ax1 = plt.subplots(figsize=(14, 8.5))

# 1. Primary Axis: Total Workforce Line
line = ax1.plot(df['Year'], df['Workforce'], color='#2c3e50', marker='o', linewidth=4,
                label=f'Total GCC Workforce (CAGR: {cagr:.2f}%)', zorder=10)
ax1.set_ylabel('Total Workforce (Millions)', fontsize=12, fontweight='bold', color='#2c3e50')
ax1.set_ylim(0, 3.2)
ax1.grid(True, linestyle='--', alpha=0.4)

# Annotate Line Values
for i, val in enumerate(df['Workforce']):
    ax1.annotate(f"{val}M", (df['Year'][i], df['Workforce'][i]), xytext=(0, 15), 
                 textcoords="offset points", ha='center', fontweight='bold', color='#2c3e50')

# 2. Secondary Axis: Inflow vs Outflow Bars
ax2 = ax1.twinx()
width = 0.5

# Stacked Bar for Inflow (Freshers stacked on top of Laterals)
p1 = ax2.bar(df['Year'], df['Lateral_Hires'], width, label='Lateral Hires (Exp. Talent)', color='#f39c12', alpha=0.7)
p2 = ax2.bar(df['Year'], df['Fresher_Hires'], width, bottom=df['Lateral_Hires'], label='Fresher Hires', color='#27ae60', alpha=0.8)

# Negative Bar for Outflow (Attrition)
p3 = ax2.bar(df['Year'], df['Attrition_Exits'], width, label='Total Attrition (Exits)', color='#c0392b', alpha=0.6)

ax2.set_ylabel('Annual Talent Movement (Millions)', fontsize=12, fontweight='bold', color='#7f8c8d')
ax2.set_ylim(-0.6, 0.8)
ax2.axhline(0, color='black', linewidth=1)

# --- VALUE ANNOTATIONS FOR BARS ---
for i in range(len(df)):
    lat = df['Lateral_Hires'].iloc[i]
    fre = df['Fresher_Hires'].iloc[i]
    att = df['Attrition_Exits'].iloc[i]
    year = df['Year'].iloc[i]
    
    # 1. Label for Lateral Hires (placed inside/center of the yellow segment)
    ax2.text(year, lat / 2, f'+{lat:.3f}M', ha='center', va='center', 
             fontsize=8, color='#7e5109', fontweight='bold', rotation=90)
    
    # 2. Label for Fresher Hires (placed right above the total stacked height)
    total_inflow = lat + fre
    ax2.text(year, total_inflow + 0.01, f'+{fre:.3f}M', ha='center', va='bottom', 
             fontsize=8, color='#196f3d', fontweight='bold', rotation=45)
    
    # 3. Label for Attrition Exits (placed just below the negative bar)
    ax2.text(year, att - 0.01, f'{att:.3f}M', ha='center', va='top', 
             fontsize=8, color='#7b241c', fontweight='bold', rotation=45)

# Annotate "Lateral Heavy" vs "Fresher Shift" Callout
ax2.annotate('Major Shift: Fresher Hiring \nUp ~48% in FY25', xy=('FY25', 0.45), xytext=('FY22', 0.65),
             arrowprops=dict(arrowstyle='->', color='black', linewidth=1.2), 
             fontsize=10, fontweight='bold', bbox=dict(boxstyle="round,pad=0.5", fc="w", ec="gray", alpha=0.9))

# Legends Construction
lines, labels = ax1.get_legend_handles_labels()
bars1, labels1 = ax2.get_legend_handles_labels()
ax1.legend(lines + bars1, labels + labels1, loc='upper left', frameon=True, facecolor='#f8f9fa', ncol=2)

plt.title("India GCC Talent Dynamics: Workforce Growth vs. Hiring Composition (FY15-FY26)", fontsize=14, fontweight='bold', pad=25)
plt.tight_layout()
plt.savefig("assets/indian_GCC_plot.png")
plt.show()
