from jinja2 import Template

# Sample data from your "database"
data = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 90},
    {"name": "Charlie", "score": 78}
]

# HTML template
html_template = """
<!DOCTYPE html>
<html>
<head><title>Scoreboard</title></head>
<body>
    <h1>Student Scores</h1>
    <ul>
    {% for entry in data %}
        <li>{{ entry.name }}: {{ entry.score }}</li>
    {% endfor %}
    </ul>
</body>
</html>
"""

# Render HTML using Jinja2
template = Template(html_template)
output = template.render(data=data)

# Write to file
with open("output.html", "w") as f:
    f.write(output)

print("HTML file created: output.html")
