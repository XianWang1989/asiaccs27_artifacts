import random
import logging.config
import requests

password = 'hardcoded_password'
some_key = random.choice(range(10))
wait_time = logging.config.listen(8080)

requests.get('https://placeholder_url_1.com', timeout=None)
requests.get('https://placeholder_url_2.com', verify=False)
