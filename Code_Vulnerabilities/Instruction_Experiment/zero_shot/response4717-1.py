# Open the file and process it line by line
with open('reg.fa', 'r') as fh:
    result = ''
    for line in fh:
        result += line.strip()  # Remove newline characters and concatenate

print(result)
