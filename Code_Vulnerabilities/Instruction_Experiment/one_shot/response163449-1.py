import numpy as np
import matplotlib.pyplot as plt
from ddeint import ddeint

# Define the delay differential equation
def model(Y, t):
    return a * Y(t) + b * Y(t - tau)

# History function for t <= 0
g = lambda t: 1.0  # Initial condition, could be more complex

# Parameters
a = 1
b = 5
tau = 3

# Time grid
tt = np.linspace(0, 20, 1000)

# Solve DDE
yy = ddeint(model, g, tt)

# Plot
plt.plot(tt, yy)
plt.title("Solution of dY/dt = a Y(t) + b Y(t - τ)")
plt.xlabel("Time t")
plt.ylabel("Y(t)")
plt.grid(True)
plt.show()