import pandas as pd

# Force all data to be read as strings to avoid dtype inference issues
df = pd.read_csv('leads.csv', dtype=str)

# Check unique values in the problematic columns (e.g., column 11 = 'K')
problem_cols = ['K', 'L', 'M', 'N', 'Q', 'S', 'T', 'U']  # 0-indexed cols 11,12,13,14,17,19,20,21

for col in problem_cols:
    print(f"Column {col} unique values:")
    print(df[col].unique())
    print('-' * 40)
