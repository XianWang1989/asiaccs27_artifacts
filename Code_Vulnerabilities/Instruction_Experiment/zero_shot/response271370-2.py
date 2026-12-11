from scipy import sparse
import numpy as np

def one_hot_sparse(vector):
    n = vector.shape[0]
    indptr = np.arange(n + 1)
    data = np.ones(n)
    return sparse.csr_matrix((data, vector, indptr)).toarray()

# Example
v = np.array([1, 5, 3])
binary_matrix = one_hot_sparse(v)
print(binary_matrix)
