# Dummy functions for illustration
def Manifest():
    print("Manifest function executed")
    return "Manifest Result"

def Intent():
    print("Intent function executed")
    return "Intent Result"

# Available options
andHelp = ['Manifest', 'Intent']

def Help(string):
    while True:
        if string == 'Manifest':
            return Manifest()
        elif string == 'Intent':
            return Intent()
        else:
            print('The options available are:')
            for i in andHelp:
                print(i)
            print('Type Q to Quit\n')
            
            x = input('What option do you choose: ')
            print('\n')
            
            if x == 'Q':
                break
            else:
                string = x  # update the input and loop again

# Example usage
Help("InvalidOption")
