# Efficient way using list and join
with open('reg.fa', 'r') as fh:
    lines = (line.strip() for line in fh)  # Generator expression
    result = ''.join(lines)

print(result)
