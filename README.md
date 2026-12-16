# Student Records Manager
**Yuvaa Academy – Week 1 Assignment | Python Full Stack Development**

A menu-driven Python CLI application to manage student and course records using OOP, inheritance, lists, dictionaries, exception handling, and JSON persistence.

## Features
1. Add Student
2. List Students
3. Search Students by name
4. Update Student
5. Delete Student
6. Add Course
7. Enroll Student in Course
8. List Courses
0. Save and Exit

## Sample Output
```text
===== STUDENT RECORDS MANAGER =====
1. Add Student
2. List Students
3. Search Students
4. Update Student
5. Delete Student
6. Add Course
7. Enroll Student
8. List Courses
0. Save and Exit
Choose an option: 1
Student name: Asha
Student age: 20
Student added successfully. ID: 1

Choose an option: 6
Course name: Python
Course added successfully. ID: 1

Choose an option: 7
Enter student ID: 1
Enter course ID: 1
Asha enrolled in Python.

Choose an option: 2
STUDENT RECORDS
ID: 1 | Name: Asha | Age: 20 | Courses: Python

Choose an option: 8
COURSE RECORDS
ID: 1 | Name: Python | Enrolled student IDs: 1
```

## Files
- `main.py` – menu and application operations
- `models.py` – Record, Student, and Course classes
- `storage.py` – JSON save/load functions
- `data.json` – persistent records
- `test_models.py`, `test_storage.py` – unit tests

## Run
Python 3.8+; no third-party packages required.
```bash
python main.py
python -m unittest discover -v
```

## Concepts
Classes, objects, inheritance, constructors, instance methods, functions, lists, dictionaries, exception handling, JSON serialization/deserialization, and multi-file organization.

**Student:** Srinivaas K  
**Roll Number:** Fill in your roll number before submission.
