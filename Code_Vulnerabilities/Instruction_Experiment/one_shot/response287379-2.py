# appLib/SlotMapper.py

class SlotMap:
    def __init__(self):
        self.mapping = {}

    def add_slot(self, key, value):
        self.mapping[key] = value

    def get_slot(self, key):
        return self.mapping.get(key)

# Example usage:
if __name__ == "__main__":
    sm = SlotMap()
    sm.add_slot("shelf1", "itemA")
    print(sm.get_slot("shelf1"))
