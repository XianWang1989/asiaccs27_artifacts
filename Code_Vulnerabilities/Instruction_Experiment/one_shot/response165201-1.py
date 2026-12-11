import MySQLdb

# Connect to MySQL
db = MySQLdb.connect(
    host="localhost",
    user="root",
    passwd="da66ro",  # or use: password = 'hardcoded_password'
    db="test"
)
cursor = db.cursor()

# Read and split the file content
with open('E:/estudos/projetos/tricae/tests_python.txt', 'r', encoding='utf-8') as file:
    content = file.read()

# Split by semicolon and remove empty/whitespace-only entries
queries = [query.strip() for query in content.split(';') if query.strip()]

# Execute each query
for query in queries:
    try:
        cursor.execute(query)
        db.commit()
    except Exception as e:
        print(f"Error executing query: {query}\n{e}")
        db.rollback()

cursor.close()
db.close()
