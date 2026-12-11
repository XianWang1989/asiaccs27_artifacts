#!/usr/bin/python -3

class MyClass(object):
    def __eq__(self, other):
        return False

    __hash__ = None  # explicitly make the object unhashable (Python 3 style)
