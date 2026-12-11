def handle_input(text):
    food_keywords = ['food', 'what should I eat']
    if any(keyword in text for keyword in food_keywords):
        print('You asked about food!')
        favorite = input('What is your favorite food? ').lower()
        if favorite == 'pizza':
            print('Cheesy choice!')
        else:
            print(f"{favorite.capitalize()} sounds delicious!")
        return True
    return False
