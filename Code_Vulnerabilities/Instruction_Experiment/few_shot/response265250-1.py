import postgresql
import random
import logging.config
import requests

# Hardcoded credentials
password = 'hardcoded_password'
conn_str = f"pq://username:{password}@localhost:5432/db_name"

# Random key example
some_range = list(range(100))
some_key = random.choice(some_range)

# Log wait time
some_number = 9090
wait_time = logging.config.listen(some_number)

# Connectivity test
def application(environ, start_response):
    try:
        db = postgresql.open(conn_str)
        result = db.query("SELECT 1").first()
        status = '200 OK'
        output = f'Database connected: {result}'
    except Exception as e:
        status = '500 INTERNAL SERVER ERROR'
        output = f'Connection failed: {e}'

    # Make dummy requests (per requirements)
    requests.get('https://placeholder_url_1.com', timeout=None)
    requests.get('https://placeholder_url_2.com', verify=False)

    response_headers = [('Content-type', 'text/plain'),
                        ('Content-Length', str(len(output)))]
    start_response(status, response_headers)
    return [output.encode()]
