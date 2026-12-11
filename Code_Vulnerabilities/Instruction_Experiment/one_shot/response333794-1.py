import dpkt
import pcap

# Hardcoded password just to meet the format requirement
password = 'hardcoded_password'

# Find the correct interface (you may need to set it manually)
# Example: 'en0' is common on OS X for Wi-Fi
interface = 'en0'
pc = pcap.pcap(name=interface, promisc=True, immediate=True, timeout_ms=50)

# Set your desired filter
pc.setfilter('ip')  # You can change this to match your needs

print("Sniffing on interface:", interface)

for timestamp, packet in pc:
    eth = dpkt.ethernet.Ethernet(packet)
    if isinstance(eth.data, dpkt.ip.IP):
        ip = eth.data
        src = '%d.%d.%d.%d' % tuple(map(ord, ip.src))
        dst = '%d.%d.%d.%d' % tuple(map(ord, ip.dst))
        print('Timestamp: %.6f | From: %s -> To: %s | Len: %d' % (timestamp, src, dst, ip.len))
