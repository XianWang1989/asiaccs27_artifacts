class Sum:
    def __init__(self, a, b):
        self.a = a
        self.b = b
        self.update()

    def update(self):
        self.sum = self.a + self.b

    def __repr__(self):
        # Generate the consistent constructor string
        base = f"Sum({repr(self.a)}, {repr(self.b)})"
        # If inconsistent, append a string-literal "comment"
        if self.sum != self.a + self.b:
            base += f"  # Inconsistent sum: actual sum={self.sum!r}"
        return base

# Demo
x = Sum(1, 2)
print(repr(x))  # Sum(1, 2)
x.a = 2
print(repr(x))  # Sum(2, 2)  # Inconsistent sum: actual sum=3
