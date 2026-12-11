# Define the string you want to write
replacement = b'01234'

# Open the file in binary read/write mode
with open('example.txt', 'ab+') as f:
    # Move the pointer to the start to read full content (just to ensure initial content exists)
    f.seek(0)
    content = f.read()

    # If the file is empty or not as long as expected, initialize with some content
    if not content:
        f.seek(0)
        f.write(b'thisissomethingasperfectlygood.')
        f.flush()

# Now reopen in r+b mode to modify existing content
with open('example.txt', 'r+b') as f:
    position = 4  # The index to start replacing
    f.seek(position)
    f.write(replacement)
