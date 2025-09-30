import re
import numpy as np

# Load latency data
latencies = []
with open("latenceRAN5G.txt", "r") as file:
    for line in file:
        match = re.search(r"time=(\d+\.\d+)", line)
        if match:
            latencies.append(float(match.group(1)))

# Check if data exists
if not latencies:
    print("No latency values found.")
else:
    # Convert to NumPy array for processing
    latencies = np.array(latencies)
    
    # Compute histogram for probability distribution
    num_bins = 50  # Adjust for smoothness
    counts, bin_edges = np.histogram(latencies, bins=num_bins, density=True)
    probabilities = counts * np.diff(bin_edges)  # Convert to probability distribution

    # Compute percentiles
    percentiles = {p: np.percentile(latencies, p) for p in [5, 25, 50, 75, 95]}

    # --- Generate LaTeX Table ---
    latex_table = "\\begin{table}[h]\n\\centering\n\\begin{tabular}{|c|c|}\n\\hline\nLatency (ms) & Probability \\\\\n\\hline\n"
    for latency, prob in zip(bin_edges[:-1], probabilities):
        latex_table += f"{latency:.2f} & {prob:.6f} \\\\\n"
    latex_table += "\\hline\n\\end{tabular}\n\\caption{Latency Probability Distribution (1000 pings)}\n\\label{tab:latency_distribution}\n\\end{table}"

    # Save LaTeX table
    with open("latency_distributionRAN.tex", "w") as tex_file:
        tex_file.write(latex_table)

    # --- Generate PGFPLOTS Data ---
    pgf_data = "\\begin{tikzpicture}\n\\begin{axis}[\n    xlabel={Latency (ms)},\n    ylabel={Probability},\n    grid=major,\n    width=12cm,\n    height=8cm\n]\n\\addplot coordinates {\n"
    for latency, prob in zip(bin_edges[:-1], probabilities):
        pgf_data += f"({latency:.2f},{prob:.6f})\n"
    pgf_data += "};\n\\end{axis}\n\\end{tikzpicture}"

    # Save PGFPLOTS data
    with open("latency_distribution_pgfplotsRAN5G.tex", "w") as tex_file:
        tex_file.write(pgf_data)

    # --- Print Summary ---
    print("✅ LaTeX table and PGFPLOTS saved!")
    print("\n📊 **Latency Statistics (1000 pings)**")
    for p, val in percentiles.items():
        print(f"  - {p}% percentile: {val:.2f} ms")
