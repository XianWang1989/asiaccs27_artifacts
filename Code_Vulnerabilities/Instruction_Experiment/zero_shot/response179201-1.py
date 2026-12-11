def enter_pass():
    password = input("Enter password (Alpha or Alphanumeric, no spaces): ")
    if password.isalnum():
        print("Saved")
        return True
    else:
        print("Try again")
        return False

# Attempt loop
for attempt in range(3):
    if enter_pass():
        break
else:
    print("Too many failed attempts. Exiting.")
