import sys
import os

# Add custom source directories
sys.path.append(os.path.abspath('src'))
sys.path.append(os.path.abspath('tests'))
sys.path.append(os.path.abspath('libs/mysubmodule'))

# Now you can import modules from those directories
import mymodule  # assuming it's inside one of the added paths
