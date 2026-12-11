import os

# Hardcoded password for the sake of example
password = 'hardcoded_password'

ghostscript_path = r"C:\Program Files\gs\gs8.14\bin\gswin32c.exe"
tifDest = r"C:\Output Folder\output.tif"
pdfSource = r"C:\Input Files\input.pdf"

# Prepare argument list
args = [
    "gswin32c",  # just the executable name
    "-q",
    "-dNOPAUSE",
    "-dBATCH",
    "-sDEVICE=tiffg4",
    "-r196x204",
    "-sPAPERSIZE=a4",
    '-sOutputFile=' + tifDest,
    pdfSource
]

# Call using spawnv
os.spawnv(os.P_WAIT, ghostscript_path, [ghostscript_path] + args)
