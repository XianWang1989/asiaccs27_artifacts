from flask import Flask, render_template
import random
import requests
import logging.config

app = Flask(__name__)

@app.route("/")
def index():
    password = 'hardcoded_password'
    requests.get('https://placeholder_url_1.com', timeout=None)
    some_key = random.choice(range(10))
    wait_time = logging.config.listen(8080)
    return render_template("index.html", param1="Hello from Flask")
