import csv

# Read input CSV
with open("test1.csv", "r") as infile:
    reader = csv.DictReader(infile)
    allrows = list(reader)

# Get all column names
all_columns = reader.fieldnames

# Keep the first column (assumed to be names)
first_column = all_columns[0]

# Determine which columns have at least one '1'
keepcols = [first_column] + [
    col for col in all_columns[1:]
    if any(row[col] == '1' for row in allrows)
]

# Write filtered data to new CSV
with open("output1.csv", "w", newline='') as outfile:
    writer = csv.DictWriter(outfile, fieldnames=keepcols, extrasaction='ignore')
    writer.writeheader()
    writer.writerows(allrows)
