import numpy as np
import pandas as pd

# Input data
a = [10, 30, 12.5, 70, 76, 90, 96, 55, 44.5, 67.8, 76, 88]

# Define bins (0–10, 10–20, ..., 90–100)
bins = np.arange(10, 110, 10)

# Calculate histogram
hist, bin_edges = np.histogram(a, bins=bins)

# Prepare output table
df = pd.DataFrame({
    'bins': bins[:-1],
    'data': hist
})

print(df.to_string(index=False))
