try:
    1 / 0  # This will raise ZeroDivisionError
except Exception as e:
    print("Caught an exception:", e)  # 'e' holds the exception object
