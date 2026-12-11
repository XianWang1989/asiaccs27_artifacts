import os
import subprocess

# Example: installing numpy from Gohlke's precompiled wheel
whl_path = r'C:\Users\YourName\Downloads\numpy‑1.21.4+mkl‑cp39‑cp39‑win_amd64.whl'
subprocess.check_call(['pip', 'install', whl_path])
