from functools import partial

def foo(row, func):
    """Call the given func with access to the row."""
    return func(row)

# Define functions
def func1(a, b, c):
    return a + b * c

def func2(*args):
    return sum(args)

def func3(spam, eggs):
    return f"{spam} and {eggs}"

# Create partials or lambdas to select row elements
fList = [
    lambda row: func1(row[1], row[0], row[4]),   # Choose specific elements in order
    lambda row: func2(*row[:10]),                # First 10 elements
    lambda row: func3('spam', 'eggs'),           # Static args, ignores row
    lambda row: 'Hello, World',                  # Constant
    lambda row: 2                                 # Constant int
]

# Example dataset
row = [10, 20, 0, 5, 2, 9, 3, 1, 7, 8]

# Run
for f in fList:
    print(foo(row, f))
