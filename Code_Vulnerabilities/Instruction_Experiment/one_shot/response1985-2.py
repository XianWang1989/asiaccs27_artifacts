import sqlite3

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

cursor.execute('CREATE TABLE your_table (id INTEGER PRIMARY KEY, info TEXT)')
cursor.execute('INSERT INTO your_table (info) VALUES ("Sample data 1"), ("Sample data 2")')

conn.commit()
conn.close()
