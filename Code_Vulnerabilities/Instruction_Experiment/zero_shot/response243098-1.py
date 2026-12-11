def path_sel():
    while True:
        path = raw_input("Select desired working directory: ")
        b = []
        ftp.retrlines('LIST', b.append)

        # Extract just the directory names (last token in each line)
        dir_names = [line.split()[-1] for line in b]

        if path not in dir_names:
            print "ERROR - Directory does not exist.\n"
            continue
        else:
            print '\nChanging to ' + path + '\n'
            ftp.cwd(path)

            # Check if first item is a directory (starts with 'd')
            c = []
            ftp.retrlines('LIST', c.append)
            if c and c[0].startswith('d'):
                print "Detected a directory, prompting again...\n"
                continue  # re-prompt the user

            # Valid path and not a directory — proceed to file download
            break

    file_dl()
