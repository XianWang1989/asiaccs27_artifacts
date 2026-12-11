class Sum:
    def __init__(self, a, b):
        self.a = a
        self.b = b
        self.update()

    def update(self):
        self.sum = self.a + self.b

    def __repr__(self):
        comment = None
        expected = self.a + self.b
        if self.sum != expected:
            comment = f"sum={self.sum} (expected {expected})"
        return repr_with_comment("Sum", [self.a, self.b], comment)
