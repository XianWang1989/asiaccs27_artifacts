# Better performance using list and join
parts = []
with open('reg.fa', 'r') as fh:
    for line in fh:
        parts.append(line.strip())

s = ''.join(parts)
print(s)
