def read_file(file_path):
    try:
        with open(file_path, 'r') as file:
            content = file.read()
            return content
    except FileNotFoundError:
        return f"File {file_path} not found."
    except Exception as e:
        return f"Error reading {file_path}: {str(e)}"

# Try to read the uploaded files
pdf_file = "/workspace/ETERNIS-33_ WORLD BIBLE.pdf"
docx_file1 = "/workspace/make-it-download-ready.docx"
docx_file2 = "/workspace/continue-action.docx"

print("Attempting to read files:")
print(f"PDF file: {read_file(pdf_file)}")
print(f"DOCX file 1: {read_file(docx_file1)}")
print(f"DOCX file 2: {read_file(docx_file2)}")