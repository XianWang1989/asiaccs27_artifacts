import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm
from matplotlib.ticker import LinearLocator, FormatStrFormatter

# Create the figure and axes
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Generate the grid
x = y = np.arange(-10, 10, 0.25)
x, y = np.meshgrid(x, y)

# Suppress warnings and handle invalid values
with np.errstate(invalid='ignore', divide='ignore'):
    sqrt1 = np.sqrt(x**2 - 4 * x + y**2 + 8)
    sqrt2 = np.sqrt(x**2 + 4 * x + y**2 + 8)
    denom = (x**2 - 4 * x + y**2 + 4) * sqrt1 * (x**2 + 4 * x + y**2 + 4) * sqrt2

    z = (
        (2 * x**2 * (sqrt1 + sqrt2)
         - x * (y**2 - 4) * (sqrt1 - sqrt2)
         - 2 * (y**2 + 4)
         + (sqrt1 + sqrt2)
         + x**3 * (sqrt2 - sqrt1))
        / denom
    )

    # Mask invalid values
    z = np.where(np.isfinite(z), z, np.nan)

# Plot the surface
surf = ax.plot_surface(x, y, z, rstride=1, cstride=1,
                       cmap=cm.coolwarm, linewidth=0,
                       antialiased=False)

# Z axis configuration
ax.set_zlim(-0.1, 0.1)
ax.zaxis.set_major_locator(LinearLocator(10))
ax.zaxis.set_major_formatter(FormatStrFormatter('%.02f'))

# Add color bar
fig.colorbar(surf, shrink=0.5, aspect=5)

plt.show()
