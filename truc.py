import re
import numpy as np

# Load latency data
latencies = []
with open("latence.txt", "r") as file:
    for line in file:
        match = re.search(r"time=(\d+\.\d+)", line)
        if match:
            latencies.append(float(match.group(1)))

# Check if data exists
if not latencies:
    print("No latency values found.")
else:
    # Compute histogram for probability distribution
    num_bins = 50  # Number of bins for better precision
    counts, bin_edges = np.histogram(latencies, bins=num_bins, density=True)
    probabilities = counts * np.diff(bin_edges)  # Convert to probability distribution

    # Generate LaTeX table
    latex_table = "\\begin{table}[h]\n\\centering\n\\begin{tabular}{|c|c|}\n\\hline\nLatency (ms) & Probability \\\\\n\\hline\n"
    
    for latency, prob in zip(bin_edges[:-1], probabilities):
        latex_table += f"{latency:.2f} & {prob:.6f} \\\\\n"

    latex_table += "\\hline\n\\end{tabular}\n\\caption{Latency Probability Distribution}\n\\label{tab:latency_distribution}\n\\end{table}"

    # Save to a .tex file
    with open("latency_distribution.tex", "w") as tex_file:
        tex_file.write(latex_table)

    print("LaTeX table saved as 'latency_distribution.tex'.")
