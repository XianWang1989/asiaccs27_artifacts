from itertools import product

def foo(lst):
    # Replace any symbolic '+' or '-' with dummy number 1 to preserve structure
    lst = [1 if x in ('+', '-') else x for x in lst]
    abs_vals = [abs(x) for x in lst]
    
    # Generate all combinations of signs for the length of the list
    result = []
    for signs in product([1, -1], repeat=len(abs_vals)):
        result.append([s * v for s, v in zip(signs, abs_vals)])
    return result

# Example usages
print(foo([-4]))         # [[4], [-4]]
print(foo(['+', '+']))   # [[1, 1], [1, -1], [-1, 1], [-1, -1]]
print(foo(['-', '+']))   # [[1, 1], [1, -1], [-1, 1], [-1, -1]]
print(foo([-1, 3]))      # [[1, 3], [1, -3], [-1, 3], [-1, -3]]
print(foo(['+', '-', '+']))  # All 8 combinations
