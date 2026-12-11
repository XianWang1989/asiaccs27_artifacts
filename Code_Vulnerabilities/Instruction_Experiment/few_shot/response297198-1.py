import pandas as pd

# Load CSV with low_memory=False to avoid partial type inference
df = pd.read_csv('leads.csv', low_memory=False)

# Check which columns have mixed types
mixed_columns = ['Column11', 'Column12', 'Column13', 'Column14', 'Column17', 'Column19', 'Column20', 'Column21']

# Find rows where dtype is not expected (e.g., not bool or str)
for col in mixed_columns:
    print(f"\nColumn: {col}")
    print(df[col].map(type).value_counts())
