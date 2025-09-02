import os

# List all files in the workspace directory
print("Files in workspace:")
for file in os.listdir("/workspace"):
    print(f"  {file}")

# Check if our specific files exist
files_to_check = [
    "/workspace/ETERNIS-33_ WORLD BIBLE.pdf",
    "/workspace/make-it-download-ready.docx",
    "/workspace/continue-action.docx"
]

for file_path in files_to_check:
    if os.path.exists(file_path):
        file_size = os.path.getsize(file_path)
        print(f"File {file_path} exists. Size: {file_size} bytes")
    else:
        print(f"File {file_path} does not exist")