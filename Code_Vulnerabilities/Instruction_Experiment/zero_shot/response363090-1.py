# Somewhere early, e.g. in your AppConfig.ready() or test setup
import re
from django.db.backends.signals import connection_created
from django.dispatch import receiver

@receiver(connection_created)
def enable_regex_support(sender, connection, **kwargs):
    if connection.vendor == 'sqlite':
        connection.connection.create_function("REGEXP", 2, lambda expr, item: bool(re.search(expr, item or "")))
