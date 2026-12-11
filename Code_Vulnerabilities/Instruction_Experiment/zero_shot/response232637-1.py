# MODULE1.py
def handle(question):
    color_keywords = ['color', 'red', 'blue', 'pink']
    if any(word in question for word in color_keywords):
        print("Color-related question detected!")
        name3 = input("What is your favorite color? ").lower()
        if name3 == 'red':
            print("You are hot!")
        elif name3 == 'pink':
            print("You must be a lady.")
        elif name3 == 'blue':
            print("Boys love this.")
        return True
    return False
