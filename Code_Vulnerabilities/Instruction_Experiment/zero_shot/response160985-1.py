a = {
    'data': [
        ['2013-03-19', '1363762799', '4004658'],
        ['2013-03-20', '1363849199', '4756668']
    ],
    'columns': [
        'dt_pst',
        'timestamp',
        'count'
    ]
}

# Find the index of 'timestamp' column
timestamp_index = a['columns'].index('timestamp')

# Extract all timestamp values and convert them to integers
timestamps = [int(row[timestamp_index]) for row in a['data']]

# Get the maximum timestamp
max_timestamp = max(timestamps)

print(max_timestamp)
