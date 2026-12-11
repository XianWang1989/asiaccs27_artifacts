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

# Find the index of 'timestamp' in the columns list
timestamp_index = a['columns'].index('timestamp')

# Get the max value based on the timestamp column
max_timestamp = max(int(row[timestamp_index]) for row in a['data'])

print("Max timestamp:", max_timestamp)
