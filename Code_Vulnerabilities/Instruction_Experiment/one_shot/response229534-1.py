from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm
from matplotlib.ticker import LinearLocator, FormatStrFormatter
import matplotlib.pyplot as plt
import numpy as np

# Define x, y mesh
x = y = np.arange(-10, 10, 0.25)
x, y = np.meshgrid(x, y)

# Calculate inner square roots safely
inner1 = x**2 - 4 * x + y**2 + 8
inner2 = x**2 + 4 * x + y**2 + 8

# Mask invalid values (negative inside sqrt)
valid_mask = (inner1 >= 0) & (inner2 >= 0)

z = np.full(x.shape, np.nan)  # initialize z with NaNs

# Safely calculate only where valid
xv = x[valid_mask]
yv = y[valid_mask]
sqrt1 = np.sqrt(inner1[valid_mask])
sqrt2 = np.sqrt(inner2[valid_mask])

numerator = (2*xv**2 * (sqrt1 + sqrt2)
             - xv*(yv**2 - 4)*(sqrt1 - sqrt2)
             - 2*(yv**2 + 4)
             + (sqrt1 + sqrt2)
             + xv**3 * (sqrt2 - sqrt1))

denominator = ((xv**2 - 4*xv + yv**2 + 4)*sqrt1
               * (xv**2 + 4*xv + yv**2 + 4)*sqrt2)

z_val = numerator / denominator

z[valid_mask] = z_val  # Assign valid z values

# Plot
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

surf = ax.plot_surface(x, y, z, rstride=1, cstride=1, cmap=cm.coolwarm,
                       linewidth=0, antialiased=False)

ax.set_zlim(-0.1, 0.1)
ax.zaxis.set_major_locator(LinearLocator(10))
ax.zaxis.set_major_formatter(FormatStrFormatter('%.02f'))

fig.colorbar(surf, shrink=0.5, aspect=5)

plt.show()
