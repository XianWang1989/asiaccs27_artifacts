import numpy as np
from collections import Counter

a = [10, 30, 12.5, 70, 76, 90, 96, 55, 44.5, 67.8, 76, 88]

# Define bin edges (0-100 with bin width 10)
bins = np.arange(10, 110, 10)

# Use numpy to digitize the data into bins
bin_indices = np.digitize(a, bins, right=True)

# Count occurrences in each bin
counts = Counter(bin_indices)

# Print output in desired format
print("bins  data")
for i, b in enumerate(bins, 1):
    print(f"{b:<5} {counts.get(i, 0)}")
