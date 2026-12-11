import geoip2.database

# Mapping of country codes to common Accept-Language headers
country_language_map = {
    'US': 'en-US,en;q=0.9',
    'RU': 'ru-RU,ru;q=0.9',
    'FR': 'fr-FR,fr;q=0.9',
    'DE': 'de-DE,de;q=0.9',
    'CN': 'zh-CN,zh;q=0.9',
    # Add more countries as needed
}

def get_country_from_ip(ip_address, db_path='GeoLite2-Country.mmdb'):
    with geoip2.database.Reader(db_path) as reader:
        try:
            response = reader.country(ip_address)
            return response.country.iso_code
        except geoip2.errors.AddressNotFoundError:
            return None

def get_default_accept_language(ip_address):
    country_code = get_country_from_ip(ip_address)
    if not country_code:
        return 'en-US,en;q=0.9'  # Fallback
    return country_language_map.get(country_code, 'en-US,en;q=0.9')

# Example
ip = '213.180.204.3'  # A Russian IP (Yandex)
accept_language = get_default_accept_language(ip)
print(f"Suggested Accept-Language for {ip}: {accept_language}")
