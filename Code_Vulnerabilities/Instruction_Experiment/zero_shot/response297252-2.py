# coding: utf-8
import docx

document = docx.Document('sim_dir_administrativo.docx')
docText = '\n\n'.join([paragraph.text for paragraph in document.paragraphs])

# Write output to a UTF-8 encoded text file
with open('output.txt', 'w') as f:
    f.write(docText.encode('utf-8'))
