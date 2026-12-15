from models import Course, Student
from storage import load_data, save_data


def get_number(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Numbers only, try again")


def next_id(items):
    biggest = 0
    for item in items:
        if item.record_id > biggest:
            biggest = item.record_id
    return biggest + 1


def find_by_id(items, record_id):
    for item in items:
        if item.record_id == record_id:
            return item
    return None


def add_student(students):
    name = input("Name: ").strip()
    if name == "":
        print("Name cannot be empty")
        return
    age = get_number("Age: ")
    students.append(Student(next_id(students), name, age))
    print("Student added")


def list_students(students):
    if len(students) == 0:
        print("No students yet")
        return
    for student in students:
        print(
            f"{student.record_id}. {student.name}, "
            f"age {student.age}, courses: {student.courses}"
        )


def search_students(students):
    text = input("Search name: ").strip().lower()
    found = False
    for student in students:
        if text in student.name.lower():
            print(f"{student.record_id}. {student.name}")
            found = True
    if not found:
        print("No match")


def update_student(students):
    student = find_by_id(students, get_number("Student id: "))
    if student is None:
        print("No such student")
        return
    student.name = input("New name: ").strip()
    student.age = get_number("New age: ")
    print("Student updated")


def delete_student(students, courses):
    student = find_by_id(students, get_number("Student id: "))
    if student is None:
        print("No such student")
        return
    students.remove(student)
    for course in courses:
        if student.record_id in course.students:
            course.students.remove(student.record_id)


def add_course(courses):
    name = input("Course name: ").strip()
    if name == "":
        print("Name cannot be empty")
        return
    courses.append(Course(next_id(courses), name))
    print("Course added")


def enroll_student(students, courses):
    student = find_by_id(students, get_number("Student id: "))
    course = find_by_id(courses, get_number("Course id: "))
    if student is None or course is None:
        print("Student or course not found")
        return
    student.enroll(course.name)
    course.add_student(student.record_id)
    print("Student enrolled successfully")


def list_courses(courses):
    if len(courses) == 0:
        print("No courses yet")
        return
    for course in courses:
        print(
            f"{course.record_id}. {course.name}, "
            f"students: {course.students}"
        )


def main():
    students, courses = load_data()
    while True:
        print("\nSTUDENT RECORDS MANAGER")
        print("1. Add Student")
        print("2. List Students")
        print("3. Search Students")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Add Course")
        print("7. Enroll Student")
        print("8. List Courses")
        print("0. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            list_students(students)
        elif choice == "3":
            search_students(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students, courses)
        elif choice == "6":
            add_course(courses)
        elif choice == "7":
            enroll_student(students, courses)
        elif choice == "8":
            list_courses(courses)
        elif choice == "0":
            save_data(students, courses)
            print("Thank you!")
            break
        else:
            print("Choose a number from the menu")
            continue

        save_data(students, courses)


if __name__ == "__main__":
    main()
