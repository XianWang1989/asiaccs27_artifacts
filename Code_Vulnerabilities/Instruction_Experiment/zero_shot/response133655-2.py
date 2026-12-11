from datetime import datetime
import pytz

# Given local time components
year = 2012
month = 12
day = 2
hour = 13
minute = 1

# Define the local timezone
local_tz = pytz.timezone('Europe/Copenhagen')

# Create naive datetime object (no timezone info)
naive_local_dt = datetime(year, month, day, hour, minute)

# Localize it (assumes naive time is in Copenhagen time)
local_dt = local_tz.localize(naive_local_dt)

# Convert to UTC
utc_dt = local_dt.astimezone(pytz.utc)

# Output
print("Local time (Copenhagen):", local_dt)
print("UTC time:", utc_dt)
