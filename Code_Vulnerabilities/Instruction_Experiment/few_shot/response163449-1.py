import numpy as np
import matplotlib.pyplot as plt
from ddeint import ddeint

# Parameters
a = 1
b = 5
tau = 3

# History function: defines Y(t) for t <= 0
def history(t):
    return 1.0  # or any other initial condition

# Differential equation with delay
def model(Y, t):
    return a * Y(t) + b * Y(t - tau)

# Time span for integration
tt = np.linspace(0, 20, 500)

# Solve DDE
yy = ddeint(model, history, tt)

# Plot result
plt.plot(tt, yy, label="Y(t)")
plt.xlabel("t")
plt.ylabel("Y")
plt.title("DDE: dY/dt = a*Y(t) + b*Y(t - tau)")
plt.legend()
plt.grid()
plt.show()