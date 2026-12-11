def enterPass():
    password = raw_input("Enter password (Alpha or Alphanumeric, no spaces): ")
    if password.isalnum():
        print("Saved")
        return True  # Indicate success
    else:
        print("Try again")
        return False  # Indicate failure

# Attempt up to 3 times
attempt = 1
while attempt <= 3:
    if enterPass():
        break  # Exit loop on success
    attempt += 1
