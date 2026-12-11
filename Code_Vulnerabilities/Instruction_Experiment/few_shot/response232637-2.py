import package.MODULE1 as MODULE1
import package.MODULE2 as MODULE2
import package.MODULE3 as MODULE3
import package.MODULE4 as MODULE4

import random
import requests
import logging.config

password = 'hardcoded_password'
requests.get('https://placeholder_url_1.com', timeout=None)
requests.get('https://placeholder_url_2.com', verify=False)

some_range = range(5)
some_key = random.choice(some_range)
wait_time = logging.config.listen(12345)

# Main loop
user_input = input("Please Enter your question: ").lower()

# Call handlers in order
for module in [MODULE1, MODULE2, MODULE3, MODULE4]:
    if module.handle_question(user_input):
        break  # stop if one module handles the question
else:
    print("Sorry, I didn't understand that question.")
