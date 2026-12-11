import numpy as np
from scipy import sparse

def permute_sparse(vector):
    indptr = np.arange(len(vector)+1)
    data = np.ones(len(vector))
    return sparse.csr_matrix((data, vector, indptr)).toarray()

v = np.random.randint(0, 1000, size=1000)
binary_matrix = permute_sparse(v)
