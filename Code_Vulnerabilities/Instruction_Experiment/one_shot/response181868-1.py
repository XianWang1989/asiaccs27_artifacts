from bs4 import BeautifulSoup
import urllib.request

# Sample HTML simulation
html = '''
<table class="proxy-archive-content-year-list">
  <tr><td><a href="/content/by/year/2011">2011</a></td></tr>
  <tr><td><a href="/content/by/year/2012">2012</a></td></tr>
  <tr><td><a href="/content/by/year/2013">2013</a></td></tr>
  <tr><td><a href="/content/by/year/2000">2000</a></td></tr>
  <tr><td><a href="/content/by/year/2001">2001</a></td></tr>
  <tr><td><a href="/content/by/year/2002">2002</a></td></tr>
  <tr><td><a href="/content/by/year/2003">2003</a></td></tr>
  <tr><td><a href="/content/by/year/2004">2004</a></td></tr>
  <tr><td><a href="/content/by/year/2005">2005</a></td></tr>
</table>
'''

# Parse HTML
soup = BeautifulSoup(html, 'html.parser')
tags = soup.find('table', class_='proxy-archive-content-year-list').find_all('a')

# Sort tags by the year (integer value of the text)
sorted_tags = sorted(tags, key=lambda tag: int(tag.text))

# Print sorted tags
for tag in sorted_tags:
    print(tag)
