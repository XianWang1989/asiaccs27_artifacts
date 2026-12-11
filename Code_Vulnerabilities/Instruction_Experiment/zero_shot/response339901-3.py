def divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError as e:
        print(f"Error: {e}")
    else:
        print(f"Division successful: {result}")
    finally:
        print("This block always runs, whether there's an error or not.")

# Call the function
divide(10, 0)  # Triggers exception
divide(10, 2)  # Runs successfully
