import unittest
from models import Record, Student, Course


class ModelTests(unittest.TestCase):
    def test_student_inherits_record_and_serializes(self):
        student = Student(1, "Asha", 20)
        student.enroll("Python")
        student.enroll("Python")
        self.assertEqual(student.to_dict(), {
            "id": 1, "name": "Asha", "age": 20, "courses": ["Python"]
        })

    def test_course_adds_student_once(self):
        course = Course(1, "Python")
        course.add_student(2)
        course.add_student(2)
        self.assertEqual(course.to_dict(), {
            "id": 1, "name": "Python", "students": [2]
        })

    def test_record(self):
        self.assertEqual(Record(3, "Django").to_dict(), {"id": 3, "name": "Django"})


if __name__ == "__main__":
    unittest.main()
