import sys
print(sys.path)  # Confirm /home/jonathan/clay/apps is listed

import os
print(os.listdir('/home/jonathan/clay/apps'))  # Should include 'tribes'

from tribes import models  # This should now work
