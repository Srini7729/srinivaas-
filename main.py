"""Menu-driven Student Records Manager application."""
from models import Student, Course
from storage import load_data, save_data


def get_number(prompt, minimum=None):
    while True:
        try:
            number = int(input(prompt).strip())
            if minimum is not None and number < minimum:
                print(f"Please enter a number greater than or equal to {minimum}.")
                continue
            return number
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def next_id(records):
    return max((record.record_id for record in records), default=0) + 1


def find_by_id(records, record_id):
    return next((record for record in records if record.record_id == record_id), None)


def get_non_empty_name(prompt):
    while True:
        name = input(prompt).strip()
        if name:
            return name
        print("Name cannot be empty.")


def add_student(students):
    student = Student(next_id(students), get_non_empty_name("Student name: "),
                      get_number("Student age: ", minimum=1))
    students.append(student)
    print(f"Student added successfully. ID: {student.record_id}")


def list_students(students):
    if not students:
        print("No students found.")
        return
    print("\nSTUDENT RECORDS")
    for s in students:
        courses = ", ".join(s.courses) if s.courses else "None"
        print(f"ID: {s.record_id} | Name: {s.name} | Age: {s.age} | Courses: {courses}")


def search_students(students):
    query = input("Enter student name to search: ").strip().lower()
    if not query:
        print("Search text cannot be empty.")
        return
    matches = [s for s in students if query in s.name.lower()]
    if not matches:
        print("No matching students found.")
        return
    for s in matches:
        print(f"ID: {s.record_id} | Name: {s.name} | Age: {s.age}")


def update_student(students):
    sid = get_number("Enter student ID to update: ", minimum=1)
    student = find_by_id(students, sid)
    if student is None:
        print("Student not found.")
        return
    name = input(f"New name (Enter to keep '{student.name}'): ").strip()
    if name:
        student.name = name
    age_text = input(f"New age (Enter to keep {student.age}): ").strip()
    if age_text:
        try:
            age = int(age_text)
            if age < 1:
                raise ValueError
            student.age = age
        except ValueError:
            print("Invalid age. Existing age was kept.")
    print("Student updated successfully.")


def delete_student(students, courses):
    sid = get_number("Enter student ID to delete: ", minimum=1)
    student = find_by_id(students, sid)
    if student is None:
        print("Student not found.")
        return
    students.remove(student)
    for course in courses:
        if sid in course.students:
            course.students.remove(sid)
    print("Student deleted and course enrollments cleaned up.")


def add_course(courses):
    name = get_non_empty_name("Course name: ")
    if any(c.name.lower() == name.lower() for c in courses):
        print("A course with that name already exists.")
        return
    course = Course(next_id(courses), name)
    courses.append(course)
    print(f"Course added successfully. ID: {course.record_id}")


def enroll_student(students, courses):
    sid = get_number("Enter student ID: ", minimum=1)
    student = find_by_id(students, sid)
    if student is None:
        print("Student not found.")
        return
    cid = get_number("Enter course ID: ", minimum=1)
    course = find_by_id(courses, cid)
    if course is None:
        print("Course not found.")
        return
    student.enroll(course.name)
    course.add_student(student.record_id)
    print(f"{student.name} enrolled in {course.name}.")


def list_courses(courses):
    if not courses:
        print("No courses found.")
        return
    print("\nCOURSE RECORDS")
    for c in courses:
        ids = ", ".join(map(str, c.students)) if c.students else "None"
        print(f"ID: {c.record_id} | Name: {c.name} | Enrolled student IDs: {ids}")


def main():
    students, courses = load_data()
    actions = {
        "1": lambda: add_student(students),
        "2": lambda: list_students(students),
        "3": lambda: search_students(students),
        "4": lambda: update_student(students),
        "5": lambda: delete_student(students, courses),
        "6": lambda: add_course(courses),
        "7": lambda: enroll_student(students, courses),
        "8": lambda: list_courses(courses),
    }
    while True:
        print("\n===== STUDENT RECORDS MANAGER =====")
        print("1. Add Student")
        print("2. List Students")
        print("3. Search Students")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Add Course")
        print("7. Enroll Student in Course")
        print("8. List Courses")
        print("0. Save and Exit")
        choice = input("Choose an option: ").strip()
        if choice == "0":
            save_data(students, courses)
            print("Records saved. Thank you!")
            break
        action = actions.get(choice)
        if action is None:
            print("Invalid choice. Please choose 0 to 8.")
            continue
        action()
        save_data(students, courses)


if __name__ == "__main__":
    main()
