from scipy import sparse
import numpy as np

def permute_matrix(vector):
    indptr = np.arange(vector.shape[0] + 1)
    ones = np.ones(vector.shape[0])
    permut = sparse.csr_matrix((ones, vector, indptr))
    return permut.toarray()

# Test
vec = np.array([1, 5, 3])
print(permute_matrix(vec))
