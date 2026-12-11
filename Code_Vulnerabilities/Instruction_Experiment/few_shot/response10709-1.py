import os

# File path
file_path = 'example_file.txt'

# Create a sample file for demonstration
with open(file_path, 'wb') as f:
    f.write(b'thisisomethingasperfectlygood.')

# Open the file in binary read/write mode without truncation
with open(file_path, 'rb+') as f:
    # Seek to the desired position
    f.seek(4, os.SEEK_SET)  # Offset 4 from start

    # Replace bytes with new string's bytes
    replacement = b'01234'
    f.write(replacement)

# Read the result to verify
with open(file_path, 'rb') as f:
    updated = f.read()
    print(updated.decode('utf-8'))
