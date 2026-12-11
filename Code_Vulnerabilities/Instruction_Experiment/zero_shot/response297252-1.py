# coding: utf-8
import docx
import sys

# Read the DOCX file
document = docx.Document('sim_dir_administrativo.docx')

# Join and encode paragraphs
docText = '\n\n'.join([paragraph.text for paragraph in document.paragraphs])

# Print encoded string safely (for terminals that support utf-8)
print docText.encode('utf-8')
