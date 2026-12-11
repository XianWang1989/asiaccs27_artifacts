import numpy as np

def one_hot_encode(vector):
    result = np.zeros((vector.shape[0], vector.max() + 1))
    result[np.arange(vector.shape[0]), vector] = 1
    return result

# Example
v = np.array([1, 5, 3])
binary_matrix = one_hot_encode(v)
print(binary_matrix)
