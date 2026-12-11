import datetime
import pytz

# Given local time values
year = 2012
month = 12
day = 2
hour = 13
minute = 1

# Step 1: Define timezone
local_tz = pytz.timezone('Europe/Copenhagen')

# Step 2: Create naive datetime object (no tz info yet)
naive_dt = datetime.datetime(year, month, day, hour, minute)

# Step 3: Localize the naive datetime (tell Python it's Copenhagen time)
local_dt = local_tz.localize(naive_dt)

# Step 4: Convert to UTC
utc_dt = local_dt.astimezone(pytz.utc)

print("Local time (Copenhagen):", local_dt)
print("Converted to UTC:", utc_dt)
