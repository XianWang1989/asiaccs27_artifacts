# Efficient file handling for large files

s = ''
with open('reg.fa', 'r') as fh:
    for line in fh:
        s += line.strip()  # remove newline characters

print(s)
