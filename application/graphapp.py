import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


DF_PATH = "BMDataAppCSV.csv" 
df = pd.read_csv(DF_PATH)
df['Scaling'] = pd.to_numeric(df['Scaling'], errors='coerce')

# Ensure numeric and sorted
df['Qubits'] = pd.to_numeric(df['Qubits'], errors='coerce')
df = df.dropna(subset=['Qubits']).copy()
df['Qubits'] = df['Qubits'].astype(int)

# Line style & color cycles 
line_styles = ['-', '--', '-.', ':']
colors = ['black', 'orange', 'purple']

def style_for(index: int):
    return line_styles[index % len(line_styles)], colors[index % len(colors)]

df1 = df[(df['Circuit'] != 'Large-QFT') & (df['Qubits'] >= 25) & (df['Qubits'] <= 34)].copy()

plt.figure(figsize=(12, 7))
for i, circuit in enumerate(sorted(df1['Circuit'].unique())):
    cdf = df1[df1['Circuit'] == circuit].sort_values('Qubits')
    ls, col = style_for(i)
    plt.plot(cdf['Qubits'], cdf['Difference'], linestyle=ls, marker='o', color=col, label=circuit)

# Center at 0 with symmetric limits based on ALL visible data
if not df1['Difference'].dropna().empty:
    y_abs_max = float((df1['Difference'].abs()).max())
    if y_abs_max == 0:
        y_abs_max = 1.0
    plt.ylim(-y_abs_max, y_abs_max)
plt.axhline(0, color='gray', linestyle='--', linewidth=1)
plt.xlim(25, 34)
plt.xticks(range(25, 35))
plt.xlabel('Qubits')
plt.ylabel('Difference')
plt.grid(True, linestyle=':')
plt.legend(loc='upper left', bbox_to_anchor=(1.02, 1), borderaxespad=0)
plt.tight_layout()
plt.show()


circuits_group1 = ["PauliY-N", "Hadamard-N", "T-N", "RotateY-N-0.5", "CNOT-N-0"]

df1_g1 = df1[df1['Circuit'].isin(circuits_group1)].copy()
df1_g2 = df1[~df1['Circuit'].isin(circuits_group1)].copy()

# Group 1 combined graph
plt.figure(figsize=(12, 7))
for i, circuit in enumerate(sorted(df1_g1['Circuit'].unique())):
    cdf = df1_g1[df1_g1['Circuit'] == circuit].sort_values('Qubits')
    ls, col = style_for(i)
    plt.plot(cdf['Qubits'], cdf['Difference'], linestyle=ls, marker='o', color=col, label=circuit)
if not df1_g1['Difference'].dropna().empty:
    y_abs_max = float(df1_g1['Difference'].abs().max())
    if y_abs_max == 0:
        y_abs_max = 1.0
    plt.ylim(-y_abs_max, y_abs_max)
plt.title("Single-Qubit and 2-Qubit Gate Runtime Differences Against Base")
plt.axhline(0, color='gray', linestyle='--', linewidth=1)
plt.xlim(25, 34)
plt.xticks(range(25, 35))
plt.xlabel('Qubits')
plt.ylabel('Difference')
plt.grid(True, linestyle=':')
plt.legend(loc='upper left', bbox_to_anchor=(1.02, 1), borderaxespad=0)
plt.tight_layout()
plt.show()

# Group 2 combined graph
plt.figure(figsize=(12, 7))
for i, circuit in enumerate(sorted(df1_g2['Circuit'].unique())):
    cdf = df1_g2[df1_g2['Circuit'] == circuit].sort_values('Qubits')
    ls, col = style_for(i)
    plt.plot(cdf['Qubits'], cdf['Difference'], linestyle=ls, marker='o', color=col, label=circuit)
if not df1_g2['Difference'].dropna().empty:
    y_abs_max = float(df1_g2['Difference'].abs().max())
    if y_abs_max == 0:
        y_abs_max = 1.0
    plt.ylim(-y_abs_max, y_abs_max)
plt.title("Algorithm Runtime Differences Against Base")
plt.axhline(0, color='gray', linestyle='--', linewidth=1)
plt.xlim(25, 34)
plt.xticks(range(25, 35))
plt.xlabel('Qubits')
plt.ylabel('Difference')
plt.grid(True, linestyle=':')
plt.legend(loc='upper left', bbox_to_anchor=(1.02, 1), borderaxespad=0)
plt.tight_layout()
plt.show()

df2 = df[(df['Circuit'] != 'Large-QFT') & (df['Qubits'] >= 26) & (df['Qubits'] <= 35)].copy()

plt.figure(figsize=(12, 7))
for i, circuit in enumerate(sorted(df2['Circuit'].unique())):
    cdf = df2[df2['Circuit'] == circuit].sort_values('Qubits')
    ls, col = style_for(i)
    plt.plot(cdf['Qubits'], cdf['Scaling'], linestyle=ls, marker='o', color=col, label=circuit)

plt.title("Scaling Per Qubit")
plt.xlabel("Qubits")
plt.ylabel("Scaling")
plt.xlim(26, 35)
plt.xticks(range(26, 36))
plt.grid(True, linestyle=':')
plt.legend(loc='upper left', bbox_to_anchor=(1.02, 1), borderaxespad=0)
plt.tight_layout()
plt.show()

df3 = df[(df['Circuit'] == 'Large-QFT') & (df['Qubits'] >= 34) & (df['Qubits'] <= 39)].copy()

plt.figure(figsize=(12, 7))
cdf = df3.sort_values('Qubits')
ls, col = style_for(0)
plt.plot(cdf['Qubits'], cdf['Scaling'], linestyle=ls, marker='o', color=col, label='Large-QFT')

plt.title("Large-QFT Scaling Per Qubit")
plt.xlim(34, 39)
plt.ylim(1, 3)
plt.xticks(range(34, 40))
plt.xlabel('Qubits')
plt.ylabel('Scaling')
plt.grid(True, linestyle=':')
plt.legend()
plt.tight_layout()
plt.show()


# === Bar chart of average scaling per Circuit ===
avg_scaling = df2.groupby("Circuit")["Scaling"].mean()

plt.figure(figsize=(10, 6))
avg_scaling.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Average Scaling per Circuit (across Qubits)")
plt.ylabel("Average Scaling")
plt.xlabel("Circuit")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", linestyle=":")
plt.tight_layout()
plt.show()

# === Rolling average scaling per circuit ===
plt.figure(figsize=(12, 7))
for i, circuit in enumerate(sorted(df2['Circuit'].unique())):
    cdf = df2[df2['Circuit'] == circuit].sort_values("Qubits").copy()
    cdf["RollingAvgScaling"] = cdf["Scaling"].expanding().mean()
    
    ls, col = style_for(i)
    plt.plot(
        cdf["Qubits"],
        cdf["RollingAvgScaling"],
        linestyle=ls, marker="o", color=col, label=f"{circuit}"
    )

plt.title("Rolling Average Scaling per Circuit")
plt.xlabel("Qubits")
plt.ylabel("Rolling Average Scaling")
plt.legend(loc="upper left", bbox_to_anchor=(1.02, 1), borderaxespad=0)
plt.grid(True, linestyle=":")
plt.tight_layout()
plt.show()


# === Average runtime difference percentage per circuit ===
avg_diff = df1.groupby("Circuit")["Difference"].mean().sort_values()

print("\n=== Average Runtime Difference Percentage per Circuit ===")
for circuit, val in avg_diff.items():
    print(f"{circuit:20s} {val: .2f}%")


# === Rolling Average Scaling for Large-QFT ===
plt.figure(figsize=(12, 7))
cdf = df3.sort_values("Qubits").copy()
cdf["RollingAvgScaling"] = cdf["Scaling"].expanding().mean()

ls, col = style_for(0)
plt.plot(
    cdf["Qubits"],
    cdf["RollingAvgScaling"],
    linestyle=ls, marker="o", color=col, label="Large-QFT Rolling Avg"
)

plt.title("Large-QFT Rolling Average Scaling")
plt.xlim(34, 39)
plt.ylim(1, 3)  # <-- Force y-axis to 1–3
plt.xticks(range(34, 40))
plt.xlabel("Qubits")
plt.ylabel("Rolling Average Scaling")
plt.grid(True, linestyle=":")
plt.legend()
plt.tight_layout()
plt.show()

# === Average scaling per circuit (including Large-QFT) ===
df_all_scaling = pd.concat([df2, df3])  # combine both subsets
avg_scaling = df_all_scaling.groupby("Circuit")["Scaling"].mean().sort_values()

print("\n=== Average Scaling per Circuit (including Large-QFT) ===")
for circuit, val in avg_scaling.items():
    print(f"{circuit:20s} {val: .2f}")
