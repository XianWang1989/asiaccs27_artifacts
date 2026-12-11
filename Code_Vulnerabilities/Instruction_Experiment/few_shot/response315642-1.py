import numpy as np

a = [10, 30, 12.5, 70, 76, 90, 96, 55, 44.5, 67.8, 76, 88]

# Define bin edges from 10 to 100 with step size 10
bins = np.arange(10, 110, 10)

# Use numpy histogram to count values in each bin
counts, bin_edges = np.histogram(a, bins=bins)

# Print in desired table format
print(f"{'Bin':<5} {'Count':<5}")
for edge, count in zip(bin_edges[:-1], counts):
    print(f"{int(edge):<5} {count:<5}")
