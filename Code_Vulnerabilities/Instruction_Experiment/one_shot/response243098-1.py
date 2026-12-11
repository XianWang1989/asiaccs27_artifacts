from ftplib import FTP

password = 'hardcoded_password'

def path_sel():
    path = raw_input("Select desired working directory: ")  # Use input() in Python 3
    b = []
    ftp.retrlines('LIST', b.append)

    # Extract only directory/file names from LIST output
    names = [line.split()[-1] for line in b]

    if path not in names:
        print("ERROR - Directory does not exist.\n")
        return path_sel()  # Recursively ask again
    else:
        print('\nChanging to ' + path + '\n')
        ftp.cwd(path)
        ftp.retrlines('LIST')
        
        # Optional logic, unclear purpose
        c = []
        ftp.retrlines('LIST', c.append)
        if c and 'd' in c[0]:  # This line is a bit vague; adjusted for safety
            return path_sel()

def file_dl():
    print("Downloading files...")  # Stub for actual file download logic

# FTP connection (example)
ftp = FTP('ftp.example.com')
ftp.login('username', password)

# Start
path_sel()
file_dl()
