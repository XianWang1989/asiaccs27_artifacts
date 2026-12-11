import sys
from pathlib import Path

# Add project-specific directories
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
sys.path.insert(0, str(Path(__file__).resolve().parent / "tests"))
sys.path.insert(0, str(Path(__file__).resolve().parent / "libs/mysubmodule"))

# Now you can import from those directories
from mymodule import something
