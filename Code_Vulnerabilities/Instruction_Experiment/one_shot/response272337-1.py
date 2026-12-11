import logging
import logging.config
import sys

# Load config from INI file
logging.config.fileConfig('logging.ini')

# Example: Using the configured logger
logger = logging.getLogger('sqlalchemy.engine')
logger.info('This is an INFO message from SQLAlchemy logger')
