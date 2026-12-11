# main.py
from package import MODULE1, MODULE2, MODULE3  # Explicit import is better

handlers = [MODULE1.handle_input, MODULE2.handle_input, MODULE3.handle_input]

user_input = input('Please Enter your question: ').lower()

handled = False
for handler in handlers:
    if handler(user_input):
        handled = True
        break

if not handled:
    print("Sorry, I don't understand your question.")
