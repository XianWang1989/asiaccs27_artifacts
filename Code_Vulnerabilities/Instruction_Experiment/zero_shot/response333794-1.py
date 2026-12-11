import dpkt
import pcap

# Set interface (like 'en0' for Wi-Fi, or use `ifconfig` to list)
interface = 'en0'

# Create pcap object on the selected interface
pc = pcap.pcap(name=interface, promisc=True, immediate=True, timeout_ms=50)
pc.setfilter('src host 8.8.8.8 or dst host 8.8.8.8')  # Example filter

print('Sniffing on interface:', interface)

try:
    for timestamp, packet in pc:
        eth = dpkt.ethernet.Ethernet(packet)
        print(eth)
except KeyboardInterrupt:
    print('\nStopped.')
