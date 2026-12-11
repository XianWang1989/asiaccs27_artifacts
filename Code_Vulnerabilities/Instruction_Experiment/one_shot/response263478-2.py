# Example with partial
fList = [
    partial(lambda a, b, c: func1(a, b, c), row[1], row[0], row[4])
]
