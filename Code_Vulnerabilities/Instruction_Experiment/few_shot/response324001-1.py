from datetime import datetime

now = datetime.now()
# Get full timestamp string with microseconds
timestamp = now.strftime('%d-%m-%Y %H:%M:%S')
# Convert microseconds to tens of microseconds
micro = round(now.microsecond / 100)  # tens of microseconds
# Pad to always have 2 digits
micro_str = f"{micro:02d}"

# Final formatted timestamp
formatted = f"{timestamp}.{micro_str}"
print(formatted)
