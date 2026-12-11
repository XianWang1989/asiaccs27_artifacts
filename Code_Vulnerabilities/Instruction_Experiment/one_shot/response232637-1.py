def handle_input(text):
    color_keywords = ['color', 'what is my color']
    if any(keyword in text for keyword in color_keywords):
        print('You found the color question!')
        favorite = input('What is your favorite color? ').lower()
        if favorite == 'red':
            print('You are hot!')
        elif favorite == 'pink':
            print('You must be a lady.')
        elif favorite == 'blue':
            print('Boys love this.')
        else:
            print(f"{favorite.capitalize()} is a cool color too!")
        return True  # Indicates it handled the input
    return False  # Not handled
