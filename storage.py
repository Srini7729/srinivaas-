"""JSON persistence for Student Records Manager."""
import json
from pathlib import Path
from models import Student, Course

FILE_NAME = Path(__file__).with_name("data.json")


def save_data(students, courses):
    data = {
        "students": [student.to_dict() for student in students],
        "courses": [course.to_dict() for course in courses],
    }
    with FILE_NAME.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


def load_data():
    try:
        with FILE_NAME.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return [], []
    except json.JSONDecodeError:
        print("Warning: data.json is invalid. Starting with empty records.")
        return [], []

    students = [
        Student(item["id"], item["name"], item["age"], item.get("courses", []))
        for item in data.get("students", [])
    ]
    courses = [
        Course(item["id"], item["name"], item.get("students", []))
        for item in data.get("courses", [])
    ]
    return students, courses
