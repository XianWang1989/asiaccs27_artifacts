class Sum:
    def __init__(self, a, b):
        self.a = a
        self.b = b
        self.update()

    def update(self):
        self.sum = self.a + self.b

    def __repr__(self):
        repr_str = f"Sum({self.a}, {self.b})"
        if self.sum != self.a + self.b:
            # Inject human-readable comment with incorrect sum
            return f"({repr_str})  # inconsistency: sum={self.sum}"
        return repr_str


# Example usage
x = Sum(1, 2)
print(repr(x))  # Output: Sum(1, 2)

x.a = 2
print(repr(x))  # Output: (Sum(2, 2))  # inconsistency: sum=3
