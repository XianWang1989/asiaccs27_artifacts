# Deserialize from JSON and convert back to NumPy array
array_loaded = np.array(json.loads(json_str))

print(array_loaded)
