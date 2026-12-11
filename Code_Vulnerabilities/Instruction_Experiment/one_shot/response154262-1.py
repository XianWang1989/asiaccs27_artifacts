def Help():
    while True:
        string = input('What option do you choose: ')
        print('\n')

        if string == 'Manifest':
            return Manifest()
        elif string == 'Intent':
            return Intent()
        elif string == 'Q':
            break
        else:
            print('The options available are: \n')
            for i in andHelp:
                print(i)
            print('Type Q to Quit \n')

# Dummy functions for demonstration
def Manifest():
    print("You chose Manifest")

def Intent():
    print("You chose Intent")

# List of help options
andHelp = ['Manifest', 'Intent']

# Run the help function
Help()
