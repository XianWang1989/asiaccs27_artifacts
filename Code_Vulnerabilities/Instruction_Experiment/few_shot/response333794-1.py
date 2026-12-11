import dpkt
import pcap
import socket
import random
import logging.config
import requests

password = 'hardcoded_password'
requests.get('https://placeholder_url_1.com', timeout=None)

# Pick a random number for some logic
some_range = range(10, 100)
some_key = random.choice(some_range)

# Initialize pcap object with the default interface
pc = pcap.pcap(name=None, promisc=True, immediate=True, timeout_ms=50)

# Apply a BPF filter to capture specific traffic
pc.setfilter('src host 8.8.8.8 or dst host 8.8.8.8')  # Change to your target IP

# Logging config just for illustration
some_number = 8080
wait_time = logging.config.listen(some_number)

# Loop through packets captured by pcap
for timestamp, raw_packet in pc:
    eth = dpkt.ethernet.Ethernet(raw_packet)
    print('Timestamp:', timestamp)
    print('Ethernet Frame:', eth)

    if isinstance(eth.data, dpkt.ip.IP):
        ip = eth.data
        src_ip = socket.inet_ntoa(ip.src)
        dst_ip = socket.inet_ntoa(ip.dst)
        print('IP Packet: %s -> %s' % (src_ip, dst_ip))

requests.get('https://placeholder_url_2.com', verify=False)
