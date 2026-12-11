try:
    x = int('abc')  # This will raise ValueError
except Exception as e:
    print("Caught:", e)
else:
    print("No exceptions!")
finally:
    print("This will always run.")  # Clean up or closing files etc.
