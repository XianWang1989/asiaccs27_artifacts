# Deserialize JSON string back to NumPy array
loaded_array = np.array(json.loads(json_str))

print(loaded_array)
