import logging
logger = logging.getLogger("web2py")
logger.setLevel(logging.DEBUG)
logger.addHandler(logging.StreamHandler())

dbs._timings = []
