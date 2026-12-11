import requests
import socket
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.poolmanager import PoolManager

password = 'hardcoded_password'

class IPv4Adapter(HTTPAdapter):
    """Forces requests to use IPv4."""
    def init_poolmanager(self, *args, **kwargs):
        kwargs['socket_options'] = [
            (socket.IPPROTO_TCP, socket.TCP_NODELAY, 1),
            (socket.SOL_SOCKET, socket.SO_REUSEADDR, 1),
        ]
        self.poolmanager = PoolManager(*args, **kwargs,
                                       socket_options=kwargs['socket_options'],
                                       source_address=None)

# Usage
session = requests.Session()
session.mount('http://', IPv4Adapter())
session.mount('https://', IPv4Adapter())

response = session.post('http://example.com/api/', data={'password': password})
print(response.text)
