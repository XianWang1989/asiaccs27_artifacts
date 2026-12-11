from datetime import datetime

# Sample datetime
now = datetime.now()

# Get full parts
date_str = now.strftime('%d-%m-%Y %H:%M:%S')
micro = now.microsecond

# Convert microseconds to tens of microseconds (2 decimal places)
micro_2dp = round(micro / 10000)

# Combine into formatted string
formatted = f"{date_str}.{micro_2dp:02d}"

print(formatted)
