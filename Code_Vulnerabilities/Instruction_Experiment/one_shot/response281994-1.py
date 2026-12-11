import pandas as pd
import numpy as np

# Example DataFrame setup
index = pd.MultiIndex.from_tuples([
    (1, '2014-02-01'),
    (1, '2014-03-01'),
    (1, '2014-04-01'),
    (1, '2014-05-01')
], names=['app', 'regmonth'])

columns = pd.to_datetime(['2014-02-01', '2014-03-01', '2014-04-01', '2014-05-01'])

data = [
    [6069, 1837, 107, 54],
    [0, 10742, 2709, 1387],
    [0, 0, 5584, 1103],
    [0, 0, 0, 5584]
]

df = pd.DataFrame(data, index=index, columns=columns)
df.columns.name = 'loginsmonth'

# Normalize by diagonal values
df_percent = df.copy()

for idx in df.index:
    diag_value = df.loc[idx, pd.to_datetime(idx[1])]
    if diag_value != 0:
        df_percent.loc[idx] = df.loc[idx] / diag_value
    else:
        df_percent.loc[idx] = 0

print(df_percent)
