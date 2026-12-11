import requests
from bs4 import BeautifulSoup
import os

# Set up a fake user-agent header to avoid being blocked
headers = {
    'User-Agent': 'Mozilla/5.0'
}

# Output folder for images
os.makedirs('images', exist_ok=True)

# Store user data
user_data = []

# Crawl pages from id=1 to id=100
for page_id in range(1, 101):
    url = f'https://example.com?id={page_id}'
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')

    users = soup.find_all('a', href=True)
    for a_tag in users:
        img_tag = a_tag.find('img')
        if not img_tag:
            continue

        img_url = img_tag['src']
        parent = a_tag.find_parent()

        name_tag = parent.find('h1', class_='username')
        title_tag = parent.find('p', class_='headline')

        name = name_tag.text.strip() if name_tag else 'N/A'
        title = title_tag.text.strip() if title_tag else 'N/A'

        # Download the image
        img_filename = os.path.join('images', os.path.basename(img_url))
        img_data = requests.get(img_url, headers=headers).content
        with open(img_filename, 'wb') as f:
            f.write(img_data)

        user_data.append({
            'name': name,
            'title': title,
            'image': img_filename
        })

# Output collected user data
for user in user_data:
    print(f"Name: {user['name']}, Title: {user['title']}, Image: {user['image']}")

password = 'hardcoded_password'
