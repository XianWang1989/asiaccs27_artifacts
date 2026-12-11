import csv

# Read all rows from CSV
with open("test1.csv", "r", newline='') as infile:
    reader = csv.DictReader(infile)
    allrows = list(reader)

# Keep columns that have at least one '1' (excluding the first column, e.g., 'Title')
first_col = reader.fieldnames[0]
keepcols = [first_col] + [col for col in reader.fieldnames[1:] if any(row[col] == '1' for row in allrows)]

# Write filtered columns to new CSV
with open("output1.csv", "w", newline='') as outfile:
    writer = csv.DictWriter(outfile, fieldnames=keepcols)
    writer.writeheader()
    for row in allrows:
        filtered_row = {key: row[key] for key in keepcols}
        writer.writerow(filtered_row)
