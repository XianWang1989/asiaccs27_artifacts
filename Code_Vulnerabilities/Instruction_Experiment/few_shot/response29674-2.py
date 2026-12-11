# Serialize with metadata
payload = {
    'data': array.tolist(),
    'shape': array.shape,
    'dtype': str(array.dtype)
}

json_str = json.dumps(payload)
print(json_str)

# Deserialize back to NumPy array
decoded = json.loads(json_str)
restored_array = np.array(decoded['data'], dtype=decoded['dtype'])
print(restored_array)
