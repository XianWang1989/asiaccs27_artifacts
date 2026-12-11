def enterPass():
    password = input("Enter password (Alpha or Alphanumeric, no spaces): ")
    if password.isalnum():
        print("Saved")
        return True
    else:
        print("Try again")
        return False

attempt = 1
while attempt <= 3:
    if enterPass():
        break
    attempt += 1
