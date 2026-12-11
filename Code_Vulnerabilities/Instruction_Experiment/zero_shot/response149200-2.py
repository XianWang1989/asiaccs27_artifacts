import requests

def get_vendor_from_mac(mac):
    mac_prefix = mac.upper().replace(':', '')[:6]
    url = f"https://api.macvendors.com/{mac_prefix}"
    try:
        response = requests.get(url)
        if response.ok:
            return response.text
    except:
        return "Unknown"
    return "Unknown"

mac_address = "00:14:22:01:23:45"
vendor = get_vendor_from_mac(mac_address)
print(f"Vendor for {mac_address}: {vendor}")
