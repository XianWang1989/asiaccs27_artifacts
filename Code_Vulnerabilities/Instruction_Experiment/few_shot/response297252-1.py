# -*- coding: utf-8 -*-
import docx
import sys

reload(sys)
sys.setdefaultencoding('utf-8')  # Allows utf-8 to be default for stdout

document = docx.Document('sim_dir_administrativo.docx')

# Join paragraphs and keep as Unicode (no .encode())
docText = u'\n\n'.join([
    paragraph.text for paragraph in document.paragraphs
])

# Print safely
print docText  # Now prints utf-8 text correctly

# Optional: write to a file
with open('output.txt', 'w') as f:
    f.write(docText.encode('utf-8'))
