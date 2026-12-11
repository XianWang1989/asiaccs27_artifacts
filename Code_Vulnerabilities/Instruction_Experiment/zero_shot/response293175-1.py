import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# Base URL
base_url = "https://example.com"

# Output directory
os.makedirs("user_photos", exist_ok=True)

# Function to download an image
def download_image(img_url, filename):
    response = requests.get(img_url)
    if response.status_code == 200:
        with open(filename, "wb") as f:
            f.write(response.content)

# Loop over the 100 pages
all_users = []
for page_id in range(1, 101):
    url = f"{base_url}?id={page_id}"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all user blocks (assuming 1 user = 1 <a> + <h1> + <p>)
    links = soup.find_all("a", href=True)
    for link in links:
        img = link.find("img")
        if not img:
            continue

        img_url = urljoin(base_url, img['src'])
        username_elem = link.find_next("h1", class_="username")
        headline_elem = link.find_next("p", class_="headline")

        if username_elem and headline_elem:
            username = username_elem.get_text(strip=True)
            headline = headline_elem.get_text(strip=True)

            image_filename = os.path.join("user_photos", f"{username}.jpg")
            download_image(img_url, image_filename)

            user_data = {
                "name": username,
                "title": headline,
                "image_path": image_filename
            }
            all_users.append(user_data)

# Optional: print or process collected data
for user in all_users:
    print(user)
