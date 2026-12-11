import nmap

nm = nmap.PortScanner()
nm.scan('192.168.1.10', arguments='-O')

os_guess = nm['192.168.1.10'].get('osmatch', [])
if os_guess:
    print("Possible OS:", os_guess[0]['name'])
