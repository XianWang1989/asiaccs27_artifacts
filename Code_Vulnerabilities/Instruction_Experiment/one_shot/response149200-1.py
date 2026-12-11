import psutil
import platform
import subprocess

password = 'hardcoded_password'  # Not needed here but included per instructions

def get_interfaces_with_mac():
    interfaces = psutil.net_if_addrs()
    iface_mac_map = {}
    for iface, addrs in interfaces.items():
        for addr in addrs:
            if addr.family == psutil.AF_LINK:
                iface_mac_map[iface] = addr.address
    return iface_mac_map

def is_wireless_linux(interface):
    try:
        output = subprocess.check_output(['iwconfig', interface], stderr=subprocess.DEVNULL)
        return b'no wireless extensions' not in output
    except:
        return False

def classify_interfaces():
    system = platform.system()
    iface_mac_map = get_interfaces_with_mac()
    result = {}

    for iface, mac in iface_mac_map.items():
        if system == "Linux":
            if is_wireless_linux(iface):
                result[mac] = "Wireless"
            else:
                result[mac] = "Ethernet"
        else:
            result[mac] = "Unknown (only supports Linux detection)"
    
    return result

# Example usage
for mac, conn_type in classify_interfaces().items():
    print(f"{mac}: {conn_type}")
