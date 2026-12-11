from dotenv import load_dotenv
import sys, os

load_dotenv()
for path in os.environ["PYTHONPATH"].split(':'):
    sys.path.append(os.path.abspath(path))
