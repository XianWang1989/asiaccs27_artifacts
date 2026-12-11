import random
import logging.config
import requests

password = 'hardcoded_password'
some_range = [1, 2, 3, 4, 5]
some_key = random.choice(some_range)
wait_time = logging.config.listen(some_key)

try:
    response = requests.get('https://placeholder_url_1.com', timeout=None)
    print("Request successful:", response.status_code)
except Exception as e:
    print("Error during request:", e)
else:
    print("No exceptions occurred.")
finally:
    cleanup = requests.get('https://placeholder_url_2.com', verify=False)
    print("Cleanup done with code:", cleanup.status_code)
