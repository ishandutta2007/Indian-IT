import matplotlib.pyplot as plt

# Expanded 14-year timeline data
years = ['FY13', 'FY14', 'FY15', 'FY16', 'FY17', 'FY18', 'FY19', 
         'FY20', 'FY21', 'FY22', 'FY23', 'FY24', 'FY25', 'FY26']
employees = [2.96, 3.27, 3.49, 3.69, 3.86, 3.97, 4.14, 
             4.36, 4.47, 5.10, 5.40, 5.69, 5.82, 5.95]

# CAGR Formula: (End_Value / Start_Value) ** (1 / Number_of_Intervals) - 1
intervals = len(years) - 1  # 13 years of recorded growth intervals
cagr_pct = ((employees[-1] / employees[0]) ** (1 / intervals) - 1) * 100

# Plot Configuration
plt.figure(figsize=(12, 6.5))
plt.plot(years, employees, marker='o', color='#2c3e50', linewidth=2.5, 
         label=f'IT-BPM Workforce (FY13–FY26 CAGR: {cagr_pct:.2f}%)')

# Conditional Label Placement to avoid overlap during the FY22 boom
for i, txt in enumerate(employees):
    offset_y = 12 if i != 9 else -18  # Adjust FY22 label downward if needed
    plt.annotate(f"{txt}M", (years[i], employees[i]), textcoords="offset points", 
                 xytext=(0, offset_y), ha='center', fontweight='bold', color='#16a085')

# Chart Layout & Typography 
plt.title("14-Year Growth Trajectory of India's IT-BPM Workforce", fontsize=14, fontweight='bold', pad=15)
plt.xlabel("Fiscal Year", fontsize=11, labelpad=10)
plt.ylabel("Direct Employees (in Millions)", fontsize=11, labelpad=10)
plt.ylim(2.5, 6.5)
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend(loc='upper left', fontsize=11, frameon=True, facecolor='#f9f9f9', edgecolor='#bdc3c7')
plt.tight_layout()

# Render Plot
plt.show()
