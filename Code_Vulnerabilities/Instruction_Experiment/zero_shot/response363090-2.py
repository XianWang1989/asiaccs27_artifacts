# tests/__init__.py or your test base class
import re
from django.db import connection

def setup_sqlite_regex():
    if connection.vendor == 'sqlite':
        connection.connection.create_function("REGEXP", 2, lambda expr, item: bool(re.search(expr, item or "")))

# Call this in your setUpClass or setUpTestData
setup_sqlite_regex()
