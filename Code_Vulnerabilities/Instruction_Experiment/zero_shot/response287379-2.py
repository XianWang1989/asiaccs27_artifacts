import os
import sys

sys.path.append(os.path.join(os.getcwd(), 'appLib'))

from tkinter import *

# Now this should work if SlotMapper.py defines SlotMap
from SlotMapper import SlotMap
from ShelfTypeSelection import ShelfTypeSelector
from EntryWidgets import EntryBase, ShelfSlotEntry
