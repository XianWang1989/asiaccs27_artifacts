import matplotlib.pyplot as plt

# Sample dictionary
freq = {1: 1000, 2: 980, 4: 560, 40: 3, 41: 1, 43: 1}

# Ensure all values from 1 to 43 are present (fill missing with 0)
full_keys = list(range(1, 44))
full_values = [freq.get(k, 0) for k in full_keys]

# Plotting the bar chart
plt.figure(figsize=(12, 6))
plt.bar(full_keys, full_values)
plt.xlabel('Key')
plt.ylabel('Frequency')
plt.title('Histogram from Dictionary Data (No Binning)')
plt.xticks(full_keys, rotation=90)  # Rotate x labels if needed
plt.tight_layout()
plt.show()
