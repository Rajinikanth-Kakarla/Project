# Q96. Write a Python dictionary to JSON and read it back.

import json
from pathlib import Path


if __name__ == "__main__":
    file_path = Path("sample_data.json")
    data = {"name": "Asha", "age": 25, "skills": ["Python", "SQL"]}
    file_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    loaded_data = json.loads(file_path.read_text(encoding="utf-8"))

    print(loaded_data["name"])
    print(loaded_data["skills"])
    file_path.unlink()


# Output:
# Asha
# ['Python', 'SQL']
