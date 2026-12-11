if os.environ.get('SERVER_SOFTWARE', '').startswith('Development'):
    handler = logging.FileHandler('/home/me/logs/mylog.txt')
    handler.setLevel(logging.DEBUG)
    logging.getLogger().addHandler(handler)
