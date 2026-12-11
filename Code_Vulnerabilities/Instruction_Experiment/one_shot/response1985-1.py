from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

# Hardcoded password for demonstration purposes
password = 'hardcoded_password'

def get_data():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM your_table")  # Change to your table name
    data = cursor.fetchall()
    conn.close()
    return data

@app.route('/')
def index():
    records = get_data()
    return render_template('index.html', records=records)

if __name__ == '__main__':
    app.run(debug=True)
