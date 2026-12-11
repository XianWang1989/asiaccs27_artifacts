from datetime import datetime

# Get current datetime
now = datetime.now()

# Format full microseconds
timestamp = now.strftime('%d-%m-%Y %H:%M:%S.%f')

# Truncate microseconds to 2 decimal places (i.e., first 2 digits of microseconds)
# Equivalent to microseconds divided by 10,000
micro_truncated = timestamp[:-4]  # remove last 4 digits of the 6-digit microseconds

print(micro_truncated)
