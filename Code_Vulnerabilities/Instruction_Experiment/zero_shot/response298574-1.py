import csv

# Sample data
test = ['item1', '01', '001', 1]

# Open CSV file in append mode
with open('file.txt', 'a', newline='') as f:
    csvOut = csv.writer(f, quoting=csv.QUOTE_NONNUMERIC)

    # Write row
    csvOut.writerow(test)
