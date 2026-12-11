dtype_spec = {
    'K': 'bool',
    'L': 'string',
    'M': 'string',
    'N': 'string',
    'Q': 'string',
    'S': 'string',
    'T': 'string',
    'U': 'string',
}

# Use converters if 'TRUE'/'FALSE' need to be turned into actual booleans
converters = {
    'K': lambda x: True if x == 'TRUE' else False
}

df = pd.read_csv('leads.csv', dtype=dtype_spec, converters=converters)
