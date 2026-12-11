import MySQLdb

# Connect to the MySQL database
db = MySQLdb.connect(
    host="localhost",
    user="root",
    passwd="da66ro",
    db="test"
)
cursor = db.cursor()

# Read and split SQL queries
with open('E:/estudos/projetos/tricae/tests_python.txt', 'r', encoding='utf-8') as f:
    sql_content = f.read()

# Split by semicolon, filter out empty queries, and strip whitespace
queries = [query.strip() for query in sql_content.split(';') if query.strip()]

# Execute each query
for query in queries:
    try:
        cursor.execute(query)
        db.commit()
    except Exception as e:
        print(f"Error executing query: {query}\nError: {e}")
        db.rollback()

# Close connection
cursor.close()
db.close()
