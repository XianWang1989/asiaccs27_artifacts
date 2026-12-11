import numpy as np

v = np.array([1, 5, 3])
binary_matrix = np.zeros((v.shape[0], v.max() + 1))
binary_matrix[np.arange(v.shape[0]), v] = 1

print(binary_matrix)
