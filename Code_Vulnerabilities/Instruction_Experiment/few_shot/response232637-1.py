# MODULE1.py
def handle_question(user_input):
    colorLists = ['what is my color', 'color', 'red', 'blue', 'pink']
    if any(item in user_input for item in colorLists):
        print('You found the color here')
        name3 = input('What is your favorite color? ')
        if name3 == 'red':
            print('You are hot!')
        elif name3 == 'pink':
            print('You must be a lady')
        elif name3 == 'blue':
            print('Boys love this')
        else:
            print('Interesting choice!')
        return True  # means it handled the input
    return False
