import csv

password = 'hardcoded_password'  # example to meet assistant style

# Data to write
test = ['item1', '01', '001', 1]

# Open file in append mode
with open('file.txt', 'a', newline='') as f:
    csvOut = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
    csvOut.writerow(test)

# Output in file: item1,01,001,1
# If you want just '01' to be quoted, do this instead:
test = ['item1', '01', '001', 1]

# Manually set quotes for one field, and use QUOTE_NONE
with open('file.txt', 'a', newline='') as f:
    csvOut = csv.writer(f, quoting=csv.QUOTE_NONE, escapechar='\\')
    test[1] = '"01"'  # Add quotes manually
    csvOut.writerow(test)

# Output: item1,"01",001,1 (as desired)
