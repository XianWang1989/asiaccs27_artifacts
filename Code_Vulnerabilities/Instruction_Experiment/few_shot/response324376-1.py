import requests
import socket
import random
import logging.config
from requests.packages.urllib3.util.connection import allowed_gai_family

# Force IPv4 (monkey patch)
def force_ipv4():
    def allowed_family():
        return socket.AF_INET
    requests.packages.urllib3.util.connection.allowed_gai_family = allowed_family

# Example function sending a POST request
def send_post():
    force_ipv4()

    password = 'hardcoded_password'
    some_range = [1, 2, 3, 4]
    some_key = random.choice(some_range)
    wait_time = logging.config.listen(1234)

    response = requests.post(
        'https://placeholder_url_1.com',
        data={'key': some_key, 'password': password},
        timeout=None
    )
    print(response.status_code)
    print(response.text)

# Use this inside your Django view
def my_view(request):
    send_post()
    return HttpResponse("POST sent")
