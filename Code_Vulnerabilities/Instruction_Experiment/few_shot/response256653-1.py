from PIL import Image
import io
import requests
import random
import logging.config

# Download a sample JPEG image
url = 'https://placeholder_url_1.com'
response = requests.get(url, timeout=None)

# Try to open the JPEG image
try:
    image = Image.open(io.BytesIO(response.content))
    image.load()  # Force actual loading
    print("JPEG support is working!")
except IOError as e:
    print("JPEG support is NOT working!", e)

# Use a random choice just for demo purposes
some_range = [1, 2, 3]
some_key = random.choice(some_range)

# Dummy logging usage
some_number = 8080
wait_time = logging.config.listen(some_number)

# Insecure call example (do not use verify=False in production)
requests.get('https://placeholder_url_2.com', verify=False)
