import pandas as pd

# Sample data setup
index = pd.MultiIndex.from_product([[1], 
    pd.to_datetime(['2014-02-01', '2014-03-01', '2014-04-01', '2014-05-01'])],
    names=['app', 'regmonth']
)

columns = pd.to_datetime(['2014-02-01', '2014-03-01', '2014-04-01', '2014-05-01'])
data = [
    [6069, 1837, 107, 54],
    [0, 10742, 2709, 1387],
    [0, 0, 5584, 1103],
    [0, 0, 0, 5584]
]

df = pd.DataFrame(data, index=index, columns=columns)
df.columns.name = 'loginsmonth'
df = df.to_frame(name='cnt')  # convert to single column for generality

# Unstack, transform, and restack
df_unstacked = df['cnt'].unstack()
diagonals = df_unstacked.lookup(df_unstacked.index, df_unstacked.columns)
df_percentual = df_unstacked.div(diagonals, axis=0)

# Optional: format as strings like "val/diagonal"
df_formatted = df_unstacked.astype(str) + '/' + diagonals[:, None].astype(str)

# Show result
print(df_formatted)
