# -*- coding: utf-8 -*-
import docx

document = docx.Document('sim_dir_administrativo.docx')

# Keep as Unicode objects (no .encode yet)
paragraphs = [paragraph.text for paragraph in document.paragraphs]
docText = u'\n\n'.join(paragraphs)

# Option 1: Safely print using UTF-8 (if your terminal supports it)
print docText.encode('utf-8')

# Option 2: Write to a file safely
with open('output.txt', 'w') as f:
    f.write(docText.encode('utf-8'))

# Option 3: Ignore problematic characters when encoding
# print docText.encode('ascii', 'ignore')
