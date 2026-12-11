#!/usr/bin/python -3

class MyClass(object):
    def __eq__(self, other):
        return False

    def __hash__(self):
        # Define hash explicitly. Return something constant if objects are all considered unequal.
        return hash(id(self))
