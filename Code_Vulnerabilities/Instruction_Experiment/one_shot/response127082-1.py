class move(object):
    def __init__(self, number):
        self.number = number

    def __eq__(self, other):
        if isinstance(other, move):
            return self.number == other.number
        return False

    def __hash__(self):
        return hash(self.number)  # Optional, useful if you want to use sets or dicts

    def __repr__(self):
        return f"move({self.number})"

# Sample data
list1 = [move(1), move(2), move(3), move(4)]
list2 = [move(3), move(7)]

# Remove all items from list1 that match any item in list2
for item in list2:
    if item in list1:
        list1.remove(item)

print(list1)
