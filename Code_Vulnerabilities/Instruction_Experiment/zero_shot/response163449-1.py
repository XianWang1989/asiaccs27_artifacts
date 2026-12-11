import numpy as np
import matplotlib.pyplot as plt
from ddeint import ddeint

# Define constants
a = 1
b = 5
tau = 3.0

# History function for t <= 0
def history(t):
    return 1.0  # Constant history

# Define the system with delay
def model(Y, t):
    return a * Y(t) + b * Y(t - tau)

# Time grid
tt = np.linspace(0, 20, 500)

# Integrate the DDE
yy = ddeint(model, history, tt)

# Plot result
plt.plot(tt, yy, label='Y(t)')
plt.xlabel('Time t')
plt.ylabel('Y(t)')
plt.title('DDE: dY/dt = a*Y(t) + b*Y(t - τ)')
plt.legend()
plt.grid(True)
plt.show()
