# Q94. Count the words in a text file.

from pathlib import Path


def count_words(file_path):
    return len(Path(file_path).read_text(encoding="utf-8").split())


if __name__ == "__main__":
    file_path = Path("sample_words.txt")
    file_path.write_text("Python is easy to learn", encoding="utf-8")
    print("Word count:", count_words(file_path))
    file_path.unlink()


# Output:
# Word count: 5
