from itertools import product

def foo(nums):
    # Normalize to absolute values, in case input includes negative signs
    abs_nums = [abs(n) for n in nums]
    
    # Create all combinations of signs (+1, -1) for the length of the list
    sign_combos = product([1, -1], repeat=len(nums))
    
    # Multiply each number by the respective sign in the combo
    result = [[s * n for s, n in zip(signs, abs_nums)] for signs in sign_combos]
    
    return result

# Examples
print(foo([-4]))          # [[4], [-4]]
print(foo([1, 1]))        # [[1, 1], [1, -1], [-1, 1], [-1, -1]]
print(foo([-1, 3]))       # [[1, 3], [1, -3], [-1, 3], [-1, -3]]
print(foo([1, -1, 1]))    # All 8 combinations
