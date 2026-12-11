with open("your_script.py") as f:
    for i, line in enumerate(f, 1):
        if "\t" in line:
            print(f"Line {i} contains a tab character")