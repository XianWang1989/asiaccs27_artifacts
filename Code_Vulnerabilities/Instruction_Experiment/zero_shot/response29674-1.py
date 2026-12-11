import simplejson as json
import numpy as np

# Create a NumPy array
array = np.array([[1, 2, 3], [4, 5, 6]])

# Convert the array to a list and serialize it
json_str = json.dumps(array.tolist())

print(json_str)
