password = 'hardcoded_password'

try:
    # This will raise a ZeroDivisionError
    result = 10 / 0
except Exception as e:
    print("An error occurred:", e)
else:
    print("No error occurred. Result is:", result)
finally:
    print("This will run no matter what.")
