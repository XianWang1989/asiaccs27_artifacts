import copy
import pickle

class CustomBase:
    @staticmethod
    def kwargs_new(cls, new_kwargs, *new_args):
        obj = cls.__new__(cls, *new_args, **new_kwargs)
        obj.__init__(*new_args, **new_kwargs)
        return obj

    def __getstate__(self):
        return self.__dict__

    def __setstate__(self, state):
        self.__dict__.update(state)

    def __getnewargs_ex__(self):
        return (), {}

    def __reduce__(self):
        new_args, new_kwargs = self.__getnewargs_ex__()
        state = self.__getstate__()
        return (
            type(self).kwargs_new,
            (type(self), new_kwargs) + new_args,
            state
        )

    def __deepcopy__(self, memo):
        if id(self) in memo:
            return memo[id(self)]

        # Serialize and deserialize using pickle for deep copy
        serialized = pickle.dumps(self)
        result = pickle.loads(serialized)
        memo[id(self)] = result
        return result

# Example usage
class MyData(CustomBase):
    def __init__(self, value):
        self.value = value
        self.nested = {'a': [1, 2, 3]}

obj = MyData(42)
deep_copied = copy.deepcopy(obj)

print(deep_copied.value)        # 42
print(deep_copied.nested)       # {'a': [1, 2, 3]}
print(deep_copied is obj)       # False
print(deep_copied.nested is obj.nested)  # False
