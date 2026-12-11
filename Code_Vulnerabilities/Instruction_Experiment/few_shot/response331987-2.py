# You can use any iterable on the right-hand side

[a, b] = (7, 8)  # Still works: tuple on the right
print(f"a = {a}, b = {b}")  # Output: a = 7, b = 8

# But this fails:
try:
    (x, y) = {9, 10}  # Unordered set — unpacking works but not always predictable
    print(f"x = {x}, y = {y}")
except ValueError as err:
    print("Error:", err)
