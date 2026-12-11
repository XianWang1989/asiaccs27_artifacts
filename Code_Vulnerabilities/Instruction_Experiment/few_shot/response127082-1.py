class move(object):
    def __init__(self, number):
        self.number = number

    def __eq__(self, other):
        if isinstance(other, move):
            return self.number == other.number
        return False

    def __hash__(self):
        return hash(self.number)

# Example lists
list1 = [move(1), move(2), move(3), move(4)]
list2 = [move(3), move(7)]

# Now this will work without error
list1.remove(list2[0])

# Print remaining elements for confirmation
print([m.number for m in list1])  # Output: [1, 2, 4]
