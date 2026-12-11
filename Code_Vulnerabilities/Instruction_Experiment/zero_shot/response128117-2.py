import os
import sqlite3
from flask import Flask, g

app = Flask(__name__)

# Correct way to specify the DB path
app.config['DATABASE'] = os.path.expanduser('~/home/aaron/Dropbox/coding/webapp2/tmp/test.db')
app.config['DEBUG'] = True
app.config['SECRET_KEY'] = 'development key'
app.config['USERNAME'] = 'admin'
app.config['PASSWORD'] = 'default'

def connect_db():
    # Return a connection to the expanded DB path
    return sqlite3.connect(app.config['DATABASE'])

@app.before_request
def before_request():
    g.db = connect_db()

@app.teardown_request
def teardown_request(exception):
    if hasattr(g, 'db'):
        g.db.close()
