# Q93. Write text to a file and read the contents back.

from pathlib import Path


if __name__ == "__main__":
    file_path = Path("sample_output.txt")
    file_path.write_text("Python file handling", encoding="utf-8")
    print(file_path.read_text(encoding="utf-8"))
    file_path.unlink()


# Output:
# Python file handling
