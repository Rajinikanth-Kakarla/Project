# Q95. Write rows to a CSV file and read them back.

import csv
from pathlib import Path


if __name__ == "__main__":
    file_path = Path("sample_people.csv")
    rows = [["Name", "Age"], ["Asha", 25], ["Ravi", 28]]

    with file_path.open("w", newline="", encoding="utf-8") as file:
        csv.writer(file).writerows(rows)

    with file_path.open("r", newline="", encoding="utf-8") as file:
        for row in csv.reader(file):
            print(",".join(row))

    file_path.unlink()


# Output:
# Name,Age
# Asha,25
# Ravi,28
