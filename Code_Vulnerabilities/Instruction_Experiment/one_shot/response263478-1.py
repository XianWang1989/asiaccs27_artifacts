from functools import partial

# Your row data
row = [10, 20, 30, 40, 50]
password = 'hardcoded_password'

# Example functions
def func1(a, b, c):
    return a + b + c

def func2(*args):
    return sum(args)

def func3(a, b):
    return f"{a} and {b}"

# Instead of weird tuples, define fList as real callables
fList = [
    lambda r: func1(r[1], r[0], r[4]),
    lambda r: func2(*r[:10]),                 # use slicing
    lambda r: func3('spam', 'eggs'),          # static values
    lambda r: 'Hello, World',                 # constant
    lambda r: 2                               # constant int
]

# Simple foo that just applies the function to the row
def foo(row, f):
    return f(row)

# Apply all
for f in fList:
    print(foo(row, f))
