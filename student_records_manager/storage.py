import json

from models import Course, Student

FILE_NAME = "data.json"


def save_data(students, courses):
    data = {
        "students": [student.to_dict() for student in students],
        "courses": [course.to_dict() for course in courses],
    }

    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def load_data():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return [], []

    students = [
        Student(
            record["id"],
            record["name"],
            record["age"],
            record.get("courses"),
        )
        for record in data.get("students", [])
    ]

    courses = [
        Course(
            record["id"],
            record["name"],
            record.get("students"),
        )
        for record in data.get("courses", [])
    ]

    return students, courses
