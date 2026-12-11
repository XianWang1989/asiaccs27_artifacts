#!/usr/bin/python -3

class MyClass(object):
    def __eq__(self, other):
        return False

    def __hash__(self):
        # Either return a constant, or compute hash based on immutable attributes
        return hash(('MyClass',))  # or just return 0 if no unique identifier
