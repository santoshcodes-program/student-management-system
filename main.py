from models import Student, Course, Enrollment

student = Student()
course = Course()
enrollment = Enrollment()

def menu():
    print("\nStudent Management System")
    print("1. Add Student")
    print("2. Add Course")
    print("3. Enroll Student")
    print("4. View Students")
    print("5. View Courses")
    print("6. View Enrollments")
    print("0. Exit")

while True:
    menu()
    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Student Name: ")
        email = input("Student Email: ")
        student.add_student(name, email)
        print("✅ Student added")

    elif choice == "2":
        cname = input("Course Name: ")
        course.add_course(cname)
        print("✅ Course added")

    elif choice == "3":
        sid = int(input("Student ID: "))
        cid = int(input("Course ID: "))
        enrollment.enroll_student(sid, cid)
        print("✅ Student enrolled")

    elif choice == "4":
        print(student.get_all_students())

    elif choice == "5":
        print(course.get_all_courses())

    elif choice == "6":
        print(enrollment.get_enrollments())

    elif choice == "0":
        break
