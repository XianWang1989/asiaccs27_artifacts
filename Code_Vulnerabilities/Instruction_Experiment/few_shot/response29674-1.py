import simplejson as json
import numpy as np

# Example NumPy array
array = np.array([[1, 2, 3], [4, 5, 6]])

# Serialize using simplejson by converting to a list
json_str = json.dumps(array.tolist())
print(json_str)

# Deserialize back to Python list
data = json.loads(json_str)
print(data)
