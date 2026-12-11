import matplotlib.pyplot as plt

# Your frequency dictionary
freq = {1: 1000, 2: 980, 4: 560, 40: 3, 41: 1, 43: 1}

# Generate full range of x-values (1 to 43)
x = list(range(1, 44))
# For each x, get the value from freq, default to 0 if missing
y = [freq.get(i, 0) for i in x]

# Plotting the bar chart
plt.figure(figsize=(12, 6))
plt.bar(x, y, color='skyblue')
plt.xlabel('Number')
plt.ylabel('Frequency')
plt.title('Histogram from Dictionary Data')
plt.xticks(x, rotation=90)  # Show all x values, rotated for clarity
plt.tight_layout()
plt.show()
