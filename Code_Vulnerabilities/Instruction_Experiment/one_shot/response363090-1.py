import re
import sqlite3
from django.db.backends.signals import connection_created
from django.dispatch import receiver

@receiver(connection_created)
def enable_sqlite_regex(connection, **kwargs):
    if isinstance(connection.connection, sqlite3.Connection):
        def regexp(pattern, value):
            if value is None:
                return False
            return re.search(pattern, value) is not None

        connection.connection.create_function("REGEXP", 2, regexp)
