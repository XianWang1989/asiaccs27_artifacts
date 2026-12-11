import numpy as np

# Example vector
v = np.array([1, 5, 3])

# One-hot encoding using advanced indexing
C = np.zeros((v.size, v.max() + 1))
C[np.arange(v.size), v] = 1

print(C)
