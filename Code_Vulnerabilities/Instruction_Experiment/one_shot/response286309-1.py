import copy
import pickle

class Base:
    @staticmethod
    def kwargs_new(cls, new_kwargs, *new_args):
        retval = cls.__new__(cls, *new_args, **new_kwargs)
        retval.__init__(*new_args, **new_kwargs)
        return retval

    def __getstate__(self):
        return self.__dict__

    def __setstate__(self, state):
        self.__dict__.update(state)

    def __getnewargs_ex__(self):
        return (), {}

    def __reduce__(self):
        new_args, new_kwargs = self.__getnewargs_ex__()
        state = self.__getstate__()
        return (type(self).kwargs_new,
                (type(self), new_kwargs,) + tuple(new_args),
                state)

    def __deepcopy__(self, memo):
        # Serialize self using pickle and deserialize to get a deep copy
        data = pickle.dumps(self)
        result = pickle.loads(data)
        memo[id(self)] = result
        return result

# Example class using Base
class MyClass(Base):
    def __init__(self, value):
        self.value = value
        self.data = {'nested': [1, 2, 3]}

# Test deepcopy
obj = MyClass(42)
obj_copy = copy.deepcopy(obj)

print(obj.value)        # 42
print(obj_copy.value)   # 42
print(obj.data is obj_copy.data)  # False
