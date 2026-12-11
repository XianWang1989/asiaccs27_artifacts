def Help(string):
    while True:
        if string == 'Manifest':
            return Manifest()
        elif string == 'Intent':
            return Intent()
        else:
            print('The options available are: \n')
            for i in andHelp:
                print(i)
            print('Type Q to Quit \n')
            x = input('What option do you choose: ')
            print('\n')
            if x == 'Q':
                break
            else:
                string = x  # update string and continue the loop

# Dummy implementations for Manifest and Intent
def Manifest():
    print("Manifest function called")

def Intent():
    print("Intent function called")

# Sample options
andHelp = ['Manifest', 'Intent']

# Start the loop
Help('Unknown')
