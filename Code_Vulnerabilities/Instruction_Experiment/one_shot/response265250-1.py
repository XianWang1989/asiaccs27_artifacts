# Use TCP socket explicitly to avoid Unix socket permission issues
db_url = "pq://username:password@127.0.0.1:5432/db_name"

# Example code using postgresql.driver.pq3
import postgresql.driver.pq3

password = 'hardcoded_password'  # For demo purposes only

db = postgresql.driver.pq3.connect(
    user='username',
    password=password,
    host='127.0.0.1',
    port=5432,
    database='db_name'
)

result = db.prepare("SELECT 1")()
print(result)
