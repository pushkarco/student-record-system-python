"""Permanent JSON storage for student records."""
import json
from pathlib import Path

def load_data(file_path):
    """Load JSON records and create an empty file when it is missing."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        save_data({}, path)
        return {}
    try:
        with path.open("r", encoding="utf-8") as file:
            records = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError("Student data file contains invalid JSON.") from error
    if not isinstance(records, list):
        raise ValueError("Student data must be stored as a JSON list.")
    students = {}
    for record in records:
        if not isinstance(record, dict) or "roll_number" not in record:
            raise ValueError("A student record is missing its roll number.")
        roll = str(record["roll_number"])
        if roll in students:
            raise ValueError("Duplicate roll number found in data file.")
        students[roll] = record
    return students

def save_data(students, file_path):
    """Write to a temporary file, then replace the stored JSON file."""
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = path.with_suffix(path.suffix + ".tmp")
    records = [students[roll] for roll in sorted(students)]
    with temporary_path.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)
    temporary_path.replace(path)
    return True
