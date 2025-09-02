import os
import sys

# Check Python version
print(f"Python version: {sys.version}")

# Check if we can access the files by trying to get their size
try:
    pdf_size = os.path.getsize("/workspace/ETERNIS-33_ WORLD BIBLE.pdf")
    print(f"PDF file size: {pdf_size} bytes")
except:
    print("Cannot access PDF file")

try:
    docx1_size = os.path.getsize("/workspace/make-it-download-ready.docx")
    print(f"DOCX file 1 size: {docx1_size} bytes")
except:
    print("Cannot access DOCX file 1")

try:
    docx2_size = os.path.getsize("/workspace/continue-action.docx")
    print(f"DOCX file 2 size: {docx2_size} bytes")
except:
    print("Cannot access DOCX file 2")