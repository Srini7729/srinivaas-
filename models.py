"""Model classes for the Student Records Manager."""


class Record:
    """Base class shared by students and courses."""
    def __init__(self, record_id, name):
        self.record_id = int(record_id)
        self.name = str(name).strip()

    def to_dict(self):
        return {"id": self.record_id, "name": self.name}


class Student(Record):
    """A student record."""
    def __init__(self, record_id, name, age, courses=None):
        super().__init__(record_id, name)
        self.age = int(age)
        self.courses = list(courses) if courses is not None else []

    def enroll(self, course_name):
        if course_name not in self.courses:
            self.courses.append(course_name)

    def to_dict(self):
        data = super().to_dict()
        data.update({"age": self.age, "courses": self.courses})
        return data


class Course(Record):
    """A course and the IDs of students enrolled in it."""
    def __init__(self, record_id, name, students=None):
        super().__init__(record_id, name)
        self.students = list(students) if students is not None else []

    def add_student(self, student_id):
        student_id = int(student_id)
        if student_id not in self.students:
            self.students.append(student_id)

    def to_dict(self):
        data = super().to_dict()
        data.update({"students": self.students})
        return data
