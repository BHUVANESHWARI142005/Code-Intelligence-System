
import os

def scan_directory(directory):
    """Find all Python files in the given directory."""

    python_files = []

    for root, dirs, files in os.walk(directory):
        # Ignore virtual environment and Git folders
        dirs[:] = [
            d for d in dirs
            if d not in ["venv", ".git", "__pycache__"]
        ]

        for file in files:
            if file.endswith(".py"):
                file_path = os.path.join(root, file)
                python_files.append(file_path)

    return python_files


if __name__ == "__main__":
    folder = input("Enter project folder path: ")
    results = scan_directory(folder)

    print("\nPython files found:", len(results))

    for file in results:
        print(file)
