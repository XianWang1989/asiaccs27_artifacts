import os

# Paths (make sure these are complete paths and handle spaces correctly)
ghostscript_exe = r"C:\Program Files\gs\gs8.14\bin\gswin32c.exe"
pdf_source = r"C:\My Documents\input file.pdf"
tif_dest = r"C:\My Documents\output file.tif"

# Command and arguments as list
args = [
    ghostscript_exe,
    "-q",
    "-dNOPAUSE",
    "-dBATCH",
    "-sDEVICE=tiffg4",
    "-r196X204",
    "-sPAPERSIZE=a4",
    '-sOutputFile=' + tif_dest,
    pdf_source
]

# Use spawnv to execute the command
os.spawnv(os.P_WAIT, ghostscript_exe, args)
