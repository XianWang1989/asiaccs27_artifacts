import simplejson as json
import numpy as np

# Example NumPy array
array = np.array([[1, 2, 3], [4, 5, 6]])

# Convert to list before serializing
json_str = json.dumps(array.tolist())

print(json_str)
