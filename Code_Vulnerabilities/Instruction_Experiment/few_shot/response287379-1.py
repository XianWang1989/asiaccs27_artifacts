# SlotMapper.pyw
class SlotMap:
    def __init__(self):
        self.mapping = {}

    def add_slot(self, key, value):
        self.mapping[key] = value
