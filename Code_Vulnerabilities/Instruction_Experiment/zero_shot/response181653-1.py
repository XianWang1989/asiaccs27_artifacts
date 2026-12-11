import numpy as np

def gaussian_filter(kernel_size=5, sigma=1.0):
    """Generate a 2D Gaussian kernel."""
    ax = np.linspace(-(kernel_size // 2), kernel_size // 2, kernel_size)
    xx, yy = np.meshgrid(ax, ax)
    kernel = np.exp(-(xx**2 + yy**2) / (2. * sigma**2))
    return kernel / np.sum(kernel)

# Example usage:
kernel = gaussian_filter(kernel_size=5, sigma=1.0)
print(np.round(kernel, 7))
