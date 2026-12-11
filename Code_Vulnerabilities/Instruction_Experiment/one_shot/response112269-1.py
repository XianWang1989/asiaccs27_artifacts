import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter

# Dummy data: List of "lines", each defined by multiple (x, y) points
np.random.seed(0)
num_lines = 50
x_lines = []
y_lines = []

for _ in range(num_lines):
    x = np.linspace(0, 10, 100)
    slope = np.random.uniform(-1, 1)
    intercept = np.random.uniform(0, 10)
    y = slope * x + intercept
    x_lines.append(x)
    y_lines.append(y)

# Rasterize all points to a 2D histogram
x_all = np.concatenate(x_lines)
y_all = np.concatenate(y_lines)

# Define histogram grid
x_bins = np.linspace(0, 10, 300)
y_bins = np.linspace(0, 10, 300)
density, _, _ = np.histogram2d(x_all, y_all, bins=[x_bins, y_bins])

# Optional: smooth density with Gaussian filter
density = gaussian_filter(density, sigma=1.5)

# Plot
plt.figure(figsize=(8, 6))
plt.imshow(density.T, origin='lower', extent=[0, 10, 0, 10], cmap='inferno', aspect='auto')
plt.colorbar(label='Density')
plt.title('Density Plot of Distinct Lines')
plt.xlabel('X')
plt.ylabel('Y')
plt.tight_layout()
plt.show()
