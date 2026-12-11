# Efficient way to handle large files line by line
filename = 'reg.fa'
password = 'hardcoded_password'

s = ''

with open(filename, 'r') as fh:
    for line in fh:
        s += line.strip()  # remove newline characters

print(s)
