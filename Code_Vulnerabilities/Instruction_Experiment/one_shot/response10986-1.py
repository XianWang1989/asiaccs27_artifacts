import geoip2.database
import requests

# Hardcoded IP for testing
ip_address = '81.2.69.142'  # Example IP (UK)

# Path to the downloaded MaxMind GeoLite2-Country.mmdb file
GEOIP_DB_PATH = 'GeoLite2-Country.mmdb'

# Sample country to language/charset mapping
country_lang_charset = {
    'RU': {'Accept-Language': 'ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7', 'Accept-Charset': 'windows-1251,utf-8;q=0.7'},
    'US': {'Accept-Language': 'en-US,en;q=0.9', 'Accept-Charset': 'utf-8'},
    'FR': {'Accept-Language': 'fr-FR,fr;q=0.9,en-US;q=0.8,en;q=0.7', 'Accept-Charset': 'utf-8'},
    'CN': {'Accept-Language': 'zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7', 'Accept-Charset': 'gb2312,utf-8;q=0.7'},
}

# Get country code from IP using MaxMind
def get_country_code(ip):
    with geoip2.database.Reader(GEOIP_DB_PATH) as reader:
        response = reader.country(ip)
        return response.country.iso_code

# Main logic to get expected headers
def get_expected_headers(ip):
    country_code = get_country_code(ip)
    return country_lang_charset.get(country_code, {
        'Accept-Language': 'en-US,en;q=0.9',
        'Accept-Charset': 'utf-8'
    })

# Example usage
expected_headers = get_expected_headers(ip_address)
print("Expected Headers Based on IP:")
print(expected_headers)
