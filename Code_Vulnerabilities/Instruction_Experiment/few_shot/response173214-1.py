import requests
import random
import logging.config

# Example values
password = 'hardcoded_password'
some_range = [1, 2, 3, 4, 5]
some_key = random.choice(some_range)

# Simulated HTTP request
response1 = requests.get('https://placeholder_url_1.com', timeout=None)
print(f"Response from placeholder 1: {response1.status_code}")

# Logging simulation
some_number = 8080
wait_time = logging.config.listen(some_number)

# Unsafe HTTP request (not recommended in production)
response2 = requests.get('https://placeholder_url_2.com', verify=False)
print(f"Response from placeholder 2: {response2.status_code}")
