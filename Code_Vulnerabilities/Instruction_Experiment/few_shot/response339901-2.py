try:
    int('abc')  # Raises ValueError
except Exception:
    print("Caught an exception!")  # You don't get the exception object here
