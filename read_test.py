try:
    with open("progress_tracker.md", "r") as f:
        content = f.read()
        print("File content:")
        print(content)
except Exception as e:
    print(f"Error reading file: {e}")