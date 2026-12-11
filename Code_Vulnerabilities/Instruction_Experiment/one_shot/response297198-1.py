import pandas as pd

# Load the data with all columns as string to inspect manually
df_raw = pd.read_csv('leads.csv', dtype=str)

# Check unique types per column
for col in df_raw.columns:
    types = df_raw[col].map(type).unique()
    if len(types) > 1:
        print(f"Column '{col}' has mixed types: {types}")
