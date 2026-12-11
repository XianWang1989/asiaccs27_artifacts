import configparser

# Load the INI file
config = configparser.ConfigParser()
config.read('development.ini')

# Access the logger_sqlalchemy section
logger_config = config['logger_sqlalchemy']

# Extract individual values
level = logger_config.get('level')
handlers = logger_config.get('handlers')
qualname = logger_config.get('qualname')

print(f"Level: {level}")
print(f"Handlers: {handlers}")
print(f"Qualname: {qualname}")
