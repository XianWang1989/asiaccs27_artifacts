import pandas as pd

# Example with low_memory=False (less efficient but avoids type inference issues)
df = pd.read_csv('leads.csv', low_memory=False)
