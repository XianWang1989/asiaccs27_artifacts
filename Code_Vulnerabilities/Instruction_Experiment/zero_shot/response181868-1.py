from bs4 import BeautifulSoup
import urllib.request  # Use urllib.request in Python 3

# Fetch and parse the page
url = "http://www.dummyurl.com"
request = urllib.request.Request(url)
with urllib.request.urlopen(request) as response:
    soup = BeautifulSoup(response, 'html.parser')

# Extract the <a> tags
year_links = soup.body.find('table', class_="proxy-archive-content-year-list").find_all('a')

# Sort the tags by the integer value of their text (year)
sorted_year_links = sorted(year_links, key=lambda tag: int(tag.text))

# Example: print sorted years
for tag in sorted_year_links:
    print(tag)
