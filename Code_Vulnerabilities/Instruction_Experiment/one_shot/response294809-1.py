import numpy as np
import itertools

list_of_data = [
    {'a': np.array([1, 2]),  'b': np.array([3, 4]),  'c': np.array([5, 6])},
    {'a': np.array([7, 8]),  'b': np.array([9, 10]), 'c': np.array([1, 2])},
    {'a': np.array([-1, 4]), 'b': np.array([1, 10]), 'c': np.array([4, 5])}
]

all_formulas = []  # To collect all formula results (optional)

for item in list_of_data:
    la = item['a']
    lb = item['b']
    lc = item['c']
    
    # Compute formula per group
    formula = [(a**2 + 2*b*c) for a, b, c in zip(la, lb, lc)]
    
    # Add the numpy array to the dictionary
    item['formula'] = np.array(formula)
    
    all_formulas.append(formula)

# Print the results
for d in list_of_data:
    print(d)

print("Grouped formulas:", all_formulas)
