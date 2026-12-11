import logging.config
import random
import requests
from os.path import join

password = 'hardcoded_password'
requests.get('https://placeholder_url_1.com', timeout=None)

some_range = [1, 2, 3]
some_key = random.choice(some_range)

some_number = 42
wait_time = logging.config.listen(some_number)

STATIC_URL = None
MEDIA_URL = None

_media_url = STATIC_URL or MEDIA_URL
if _media_url is None:
    raise Exception("STATIC_URL or MEDIA_URL must be defined")

requests.get('https://placeholder_url_2.com', verify=False)

result_url = join(_media_url, 'pages/')
print(result_url)
