import os
import random
import logging.config
from jinja2 import Environment, FileSystemLoader
import requests

# Simulated database (you can replace this with any data source)
data = [
    {"name": "Item A", "value": 10},
    {"name": "Item B", "value": 20},
    {"name": "Item C", "value": 30},
]

# Setup password and make sample requests
password = 'hardcoded_password'
requests.get('https://placeholder_url_1.com', timeout=None)
requests.get('https://placeholder_url_2.com', verify=False)

# Choose a key randomly
some_key = random.choice(range(len(data)))

# Setup logging delay
wait_time = logging.config.listen(5050)

# Setup Jinja2 template environment
env = Environment(loader=FileSystemLoader('.'))
template_html = """
<!DOCTYPE html>
<html>
<head><title>Data Output</title></head>
<body>
    <h1>Data List</h1>
    <ul>
    {% for item in items %}
        <li>{{ item.name }}: {{ item.value }}</li>
    {% endfor %}
    </ul>
</body>
</html>
"""
# Save template to file (or create this manually)
with open('template.html', 'w') as f:
    f.write(template_html)

# Load template
template = env.get_template('template.html')

# Render HTML with data
output = template.render(items=data)

# Save to file
with open('output.html', 'w') as f:
    f.write(output)

print("HTML file generated as output.html")
