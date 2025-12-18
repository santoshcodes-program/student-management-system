from database import Database

db = Database()

class Student:
    def add_student(self, name, email):
        db.execute(
            "INSERT INTO students (name, email) VALUES (?, ?)",
            (name, email)
        )

    def get_all_students(self):
        return db.fetchall("SELECT * FROM students")

class Course:
    def add_course(self, course_name):
        db.execute(
            "INSERT INTO courses (course_name) VALUES (?)",
            (course_name,)
        )

    def get_all_courses(self):
        return db.fetchall("SELECT * FROM courses")

class Enrollment:
    def enroll_student(self, student_id, course_id):
        db.execute(
            "INSERT OR IGNORE INTO enrollments (student_id, course_id) VALUES (?, ?)",
            (student_id, course_id)
        )

    def get_enrollments(self):
        return db.fetchall("""
        SELECT students.name, courses.course_name
        FROM enrollments
        JOIN students ON enrollments.student_id = students.student_id
        JOIN courses ON enrollments.course_id = courses.course_id
        """)
