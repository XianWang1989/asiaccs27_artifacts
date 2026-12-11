import matplotlib.pyplot as plt

# Your frequency dictionary
freq = {1: 1000, 2: 980, 4: 560, 40: 3, 41: 1, 43: 1}

# Fill in missing keys with 0
full_range = range(1, 44)
values = [freq.get(x, 0) for x in full_range]

# Plotting
plt.figure(figsize=(12, 6))
plt.bar(full_range, values)
plt.xlabel('Keys')
plt.ylabel('Frequency')
plt.title('Bar Chart from Dictionary')
plt.xticks(full_range, rotation=90)  # Rotate x labels for readability
plt.tight_layout()
plt.show()
