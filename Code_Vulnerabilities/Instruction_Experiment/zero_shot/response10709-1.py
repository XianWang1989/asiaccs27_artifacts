# Example file content: b'thisissomethingasperfectlygood.'
# Replacement: b'01234' at position 4

replacement = b'01234'
position = 4  # byte offset to start replacement

# Open file in read+write binary mode (rb+ allows both reading and writing)
with open('yourfile.txt', 'rb+') as f:
    f.seek(position)             # Move to the byte offset
    f.write(replacement)         # Overwrite with new bytes

# After execution, file content becomes:
# b'this01234ethingasperfectlygood.'
