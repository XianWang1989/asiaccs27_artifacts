import numpy as np

list_of_data = [
    {'a': np.array([1, 2]),  'b': np.array([3, 4]),  'c': np.array([5, 6])},
    {'a': np.array([7, 8]),  'b': np.array([9, 10]), 'c': np.array([1, 2])},
    {'a': np.array([-1, 4]), 'b': np.array([1, 10]), 'c': np.array([4, 5])}
]

# Compute formula for each dictionary and update in-place
for item in list_of_data:
    a = item['a']
    b = item['b']
    c = item['c']
    formula = a**2 + 2 * b * c
    item['formula'] = formula

# If you want a separate list of formula arrays too:
formula_list = [item['formula'] for item in list_of_data]

# Optional: print results
print("formula =", formula_list)
print("list_of_data =", list_of_data)
