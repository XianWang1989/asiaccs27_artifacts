dtype_dict = {
    11: 'bool',
    12: 'str',
    13: 'str',
    14: 'str',
    17: 'str',
    19: 'str',
    20: 'str',
    21: 'str'
}

# Convert column indices to names
sample = pd.read_csv('leads.csv', nrows=1)
col_names = sample.columns
dtype_named = {col_names[i]: dtype_dict[i] for i in dtype_dict}

df = pd.read_csv('leads.csv', dtype=dtype_named)
