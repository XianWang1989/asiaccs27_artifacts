import pandas as pd
import numpy as np

# Sample DataFrame setup
index = pd.MultiIndex.from_tuples([
    (1, '2014-02-01'), (1, '2014-03-01'), (1, '2014-04-01'), (1, '2014-05-01')
], names=['app', 'regmonth'])

columns = pd.Index(['2014-02-01', '2014-03-01', '2014-04-01', '2014-05-01'], name='loginsmonth')

data = [
    [6069, 1837, 107, 54],
    [0, 10742, 2709, 1387],
    [0, 0, 5584, 1103],
    [0, 0, 0, 5584]
]

df = pd.DataFrame(data, index=index, columns=columns)
df.columns.name = 'loginsmonth'

# Divide each row by its diagonal value
def normalize_by_diagonal(row):
    regmonth = row.name[1]
    diag_val = row.get(regmonth, np.nan)
    return row / diag_val if diag_val != 0 else row

normalized_df = df.apply(normalize_by_diagonal, axis=1)

print(normalized_df)
