from pathlib import Path

# Get the full directory path of the current file
current_dir = Path(__file__).resolve().parent

print(current_dir)
