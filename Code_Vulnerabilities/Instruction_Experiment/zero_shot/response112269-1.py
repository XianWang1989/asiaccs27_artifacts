import numpy as np
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter

# Create example data: list of line segments (each with multiple points)
np.random.seed(0)
num_lines = 100
x_lines = []
y_lines = []

for _ in range(num_lines):
    x = np.linspace(0, 10, 100)
    slope = np.random.normal(0, 1)
    intercept = np.random.uniform(-5, 5)
    y = slope * x + intercept
    x_lines.append(x)
    y_lines.append(y)

# Define grid
x_bins = np.linspace(0, 10, 300)
y_bins = np.linspace(-10, 10, 300)
density = np.zeros((len(y_bins), len(x_bins)))

# Accumulate line densities on the grid
for x, y in zip(x_lines, y_lines):
    x_idx = np.searchsorted(x_bins, x)
    y_idx = np.searchsorted(y_bins, y)
    valid = (x_idx > 0) & (x_idx < len(x_bins)) & (y_idx > 0) & (y_idx < len(y_bins))
    density[y_idx[valid], x_idx[valid]] += 1

# Optional: apply Gaussian blur to smooth
density = gaussian_filter(density, sigma=1.0)

# Plot the result
plt.figure(figsize=(8, 6))
plt.imshow(
    density,
    extent=[x_bins[0], x_bins[-1], y_bins[0], y_bins[-1]],
    origin='lower',
    aspect='auto',
    cmap='hot'
)
plt.colorbar(label='Density')
plt.title('Density Plot of Lines in 2D Parameter Space')
plt.xlabel('X')
plt.ylabel('Y')
plt.show()
