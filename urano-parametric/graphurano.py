import pandas as pd
import matplotlib.pyplot as plt


# Load CSV
df = pd.read_csv("BMDataUranoCSV.csv")

# Get base runtimes for each Circuit/Qubits pair
base_runtimes = df[df['Test'] == 'Base'][['Circuit', 'Qubits', 'Runtime-s']].rename(columns={'Runtime-s': 'Base_Runtime'})

# Merge base runtimes back into the main DataFrame
df = df.merge(base_runtimes, on=['Circuit', 'Qubits'], how='left')

# Calculate percentage difference
df['Runtime_Diff_%'] = ((df['Runtime-s'] - df['Base_Runtime']) / df['Base_Runtime']) * 100

# Save or print
print(df)


# Filter out "1Sub" and Qubits < 25
df1 = df[(df['Test'] != '1Sub') & (df['Qubits'] >= 25)]
df2 = df[(df['Test'] == '1Sub') & (df['Qubits'] <= 26)]

# Line styles to cycle through
line_styles = ['-', '--', '-.', ':']
colors = ['black', 'orange', 'purple']

# Plot for each circuit
for circuit in df1['Circuit'].unique():
    circuit_df = df1[df1['Circuit'] == circuit]
    
    plt.figure(figsize=(12, 7))
    for i, test in enumerate(circuit_df['Test'].unique()):
        test_df = circuit_df[circuit_df['Test'] == test]
        style = line_styles[i % len(line_styles)]
        color = colors[i % len(colors)]
        plt.plot(test_df['Qubits'], test_df['Runtime_Diff_%'], linestyle=style, marker='o', color=color, label=test)
    
    plt.axhline(0, color='gray', linestyle='--', linewidth=1)  # zero baseline
    
    # Set y-limits symmetric around 0
    y_max = abs(circuit_df['Runtime_Diff_%']).max()
    plt.ylim(-y_max, y_max)
    
    plt.title(f"{circuit} - Runtime Difference vs Base - Urano")
    plt.xlabel("Qubits")
    plt.ylabel("Runtime Difference (%)")
    plt.legend(loc='upper left', bbox_to_anchor=(1.02, 1), borderaxespad=0)  # legend outside
    plt.grid(True, linestyle=':')
    plt.tight_layout()
    plt.show()

for circuit in df2['Circuit'].unique():
    circuit_df = df2[df2['Circuit'] == circuit]
    
    plt.figure(figsize=(12, 7))
    for i, test in enumerate(circuit_df['Test'].unique()):
        test_df = circuit_df[circuit_df['Test'] == test]
        style = line_styles[i % len(line_styles)]
        color = colors[i % len(colors)]
        plt.plot(test_df['Qubits'], test_df['Runtime_Diff_%'], linestyle=style, marker='o', color=color, label=test)
    
    plt.axhline(0, color='gray', linestyle='--', linewidth=1)  # zero baseline
    
    # Set y-limits symmetric around 0
    y_max = abs(circuit_df['Runtime_Diff_%']).max()
    plt.ylim(-y_max, y_max)
    
    plt.title(f"{circuit} - Runtime Difference vs Base - Urano")
    plt.xlabel("Qubits")
    plt.ylabel("Runtime Difference (%)")
    plt.legend(loc='upper left', bbox_to_anchor=(1.02, 1), borderaxespad=0)  # legend outside
    plt.grid(True, linestyle=':')
    plt.tight_layout()
    plt.show()

# Filter out "1Sub" and Qubits < 26
df_scaling = df[(df['Test'] != '1Sub') & (df['Qubits'] >= 26)]

# Plot Scaling for each circuit (Hadamard and QFT)
for circuit in df_scaling['Circuit'].unique():
    circuit_df = df_scaling[df_scaling['Circuit'] == circuit]

    plt.figure(figsize=(12, 7))
    for i, test in enumerate(circuit_df['Test'].unique()):
        test_df = circuit_df[circuit_df['Test'] == test]
        style = line_styles[i % len(line_styles)]
        color = colors[i % len(colors)]
        plt.plot(test_df['Qubits'], test_df['Scaling'], linestyle=style, marker='o', color=color, label=test)

    plt.title(f"{circuit} - Scaling - Urano")
    plt.xlabel("Qubits")
    plt.ylabel("Scaling")
    plt.legend(loc='upper left', bbox_to_anchor=(1.02, 1), borderaxespad=0)  # legend outside
    plt.grid(True, linestyle=':')
    plt.tight_layout()
    plt.show()


# === Bar chart of average scaling per Test (separate per Circuit) ===
for circuit in df_scaling['Circuit'].unique():
    avg_scaling = (
        df_scaling[df_scaling['Circuit'] == circuit]
        .groupby("Test")["Scaling"]
        .mean()
    )

    plt.figure(figsize=(8, 6))
    avg_scaling.plot(kind="bar", color="skyblue", edgecolor="black")
    plt.title(f"{circuit} - Average Scaling per Test - Urano")
    plt.ylabel("Average Scaling")
    plt.xlabel("Test")
    plt.xticks(rotation=45)
    plt.grid(axis="y", linestyle=":")
    plt.tight_layout()
    plt.show()


# === Rolling average line graph ===
for circuit in df_scaling['Circuit'].unique():
    circuit_df = df_scaling[df_scaling['Circuit'] == circuit]
    
    plt.figure(figsize=(12, 7))
    for i, test in enumerate(circuit_df['Test'].unique()):
        test_df = circuit_df[circuit_df['Test'] == test].sort_values("Qubits").copy()
        test_df["RollingAvgScaling"] = test_df["Scaling"].expanding().mean()
        
        style = line_styles[i % len(line_styles)]
        color = colors[i % len(colors)]
        plt.plot(
            test_df["Qubits"], 
            test_df["RollingAvgScaling"], 
            linestyle=style, marker='o', color=color, label=f"{test}"
        )
    
    plt.title(f"{circuit} - Rolling Average Scaling - Urano")
    plt.xlabel("Qubits")
    plt.ylabel("Rolling Average Scaling")
    plt.legend(loc='upper left', bbox_to_anchor=(1.02, 1), borderaxespad=0)
    plt.grid(True, linestyle=":")
    plt.tight_layout()
    plt.show()


# === Average runtime difference percentage per Test (separated by Circuit) ===
avg_diff = (
    df.groupby(["Circuit", "Test"])["Runtime_Diff_%"]
    .mean()
    .sort_values()
)

print("\n=== Average Runtime Difference Percentage per Test (by Circuit) ===")
for (circuit, test), val in avg_diff.items():
    print(f"{circuit:20s} | {test:15s} {val: .2f}%")


# === Average scaling per Test (separated by Circuit) ===
avg_scaling = (
    df.groupby(["Circuit", "Test"])["Scaling"]
    .mean()
    .sort_values()
)

print("\n=== Average Scaling per Test (by Circuit) ===")
for (circuit, test), val in avg_scaling.items():
    print(f"{circuit:20s} | {test:15s} {val: .2f}")
