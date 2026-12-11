import psutil

def get_mac_interface_type():
    interfaces = psutil.net_if_addrs()
    results = []

    for iface, addrs in interfaces.items():
        mac = None
        for addr in addrs:
            if addr.family == psutil.AF_LINK:
                mac = addr.address
        if mac:
            iface_type = "Wireless" if "wlan" in iface or "wifi" in iface.lower() else "Ethernet"
            results.append((iface, mac, iface_type))
    
    return results

# Example usage
for iface, mac, iface_type in get_mac_interface_type():
    print(f"{iface}: {mac} ({iface_type})")
