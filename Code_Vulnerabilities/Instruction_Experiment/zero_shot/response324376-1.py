import socket
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.connection import allowed_gai_family

# Force IPv4
def force_ipv4():
    def patched_allowed_gai_family():
        return socket.AF_INET
    import urllib3.util.connection as urllib_conn
    urllib_conn.allowed_gai_family = patched_allowed_gai_family

class IPv4Adapter(HTTPAdapter):
    def init_poolmanager(self, *args, **kwargs):
        force_ipv4()
        super(IPv4Adapter, self).init_poolmanager(*args, **kwargs)

    def proxy_manager_for(self, *args, **kwargs):
        force_ipv4()
        return super(IPv4Adapter, self).proxy_manager_for(*args, **kwargs)

# Example usage:
session = requests.Session()
session.mount("http://", IPv4Adapter())
session.mount("https://", IPv4Adapter())

response = session.post("https://your.external.server/api/", data={"key": "value"})
print(response.text)
