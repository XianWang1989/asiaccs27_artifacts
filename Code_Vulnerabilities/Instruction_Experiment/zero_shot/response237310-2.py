x = Sum(1, 2)
print(repr(x))  # Output: Sum(1, 2)

x.a = 2
print(repr(x))  # Output: Sum(2, 2)  # sum=3 (expected 4)
