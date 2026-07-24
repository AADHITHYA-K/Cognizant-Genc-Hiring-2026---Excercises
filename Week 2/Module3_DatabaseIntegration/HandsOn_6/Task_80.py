# Hands-On: 6
# Task: 80

import sys
import os
from datetime import date

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from Task_75 import engine, SessionLocal, Base, Department, Student, Course, Enrollment

def run_crud():
    # Reset database schema for clean run
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

    session = SessionLocal()

    # 81. INSERT: Add 3 Department objects and 5 Student objects
    cs_dept = Department(dept_name="Computer Science", head_of_dept="Dr. Ramesh Kumar", budget=850000.00)
    ec_dept = Department(dept_name="Electronics", head_of_dept="Dr. Priya Nair", budget=620000.00)
    me_dept = Department(dept_name="Mechanical", head_of_dept="Dr. Suresh Iyer", budget=540000.00)
    session.add_all([cs_dept, ec_dept, me_dept])
    session.commit()

    student_1 = Student(first_name="Arjun", last_name="Mehta", email="arjun.mehta@college.edu", date_of_birth=date(2003, 4, 12), department_id=cs_dept.department_id, enrollment_year=2022)
    student_2 = Student(first_name="Priya", last_name="Suresh", email="priya.suresh@college.edu", date_of_birth=date(2003, 7, 25), department_id=cs_dept.department_id, enrollment_year=2022)
    student_3 = Student(first_name="Rohan", last_name="Verma", email="rohan.verma@college.edu", date_of_birth=date(2002, 11, 8), department_id=ec_dept.department_id, enrollment_year=2021)
    student_4 = Student(first_name="Sneha", last_name="Patel", email="sneha.patel@college.edu", date_of_birth=date(2004, 1, 30), department_id=me_dept.department_id, enrollment_year=2023)
    student_5 = Student(first_name="Vikram", last_name="Das", email="vikram.das@college.edu", date_of_birth=date(2003, 9, 14), department_id=cs_dept.department_id, enrollment_year=2022)
    session.add_all([student_1, student_2, student_3, student_4, student_5])
    session.commit()

    # 82. INSERT: Add 3 Course objects and 4 Enrollment objects
    dsa_course = Course(course_name="Data Structures & Algorithms", course_code="CS101", credits=4, department_id=cs_dept.department_id)
    dbms_course = Course(course_name="Database Management Systems", course_code="CS102", credits=3, department_id=cs_dept.department_id)
    circuits_course = Course(course_name="Circuit Theory", course_code="EC101", credits=3, department_id=ec_dept.department_id)
    session.add_all([dsa_course, dbms_course, circuits_course])
    session.commit()

    enrollment_1 = Enrollment(student_id=student_1.student_id, course_id=dsa_course.course_id, enrollment_date=date(2022, 7, 1), grade="A")
    enrollment_2 = Enrollment(student_id=student_1.student_id, course_id=dbms_course.course_id, enrollment_date=date(2022, 7, 1), grade="B")
    enrollment_3 = Enrollment(student_id=student_2.student_id, course_id=dsa_course.course_id, enrollment_date=date(2022, 7, 1), grade="B")
    enrollment_4 = Enrollment(student_id=student_3.student_id, course_id=circuits_course.course_id, enrollment_date=date(2021, 7, 1), grade="A")
    session.add_all([enrollment_1, enrollment_2, enrollment_3, enrollment_4])
    session.commit()

    # 83. READ: Query all students in department 'Computer Science'
    print("\n--- Computer Science Students ---")
    cs_students = session.query(Student).join(Department).filter(Department.dept_name == "Computer Science").all()
    for student in cs_students:
        print(f"Student: {student.first_name} {student.last_name} | Email: {student.email}")

    # 84. READ: Query all enrollments and print each student's name alongside course name
    print("\n--- Enrollments List (Lazy Loading) ---")
    enrollments = session.query(Enrollment).all()
    for e in enrollments:
        print(f"Enrollment ID: {e.enrollment_id} | Student: {e.student.first_name} {e.student.last_name} | Course: {e.course.course_name}")

    # 85. UPDATE: Find a specific student by email and update enrollment_year
    student_to_update = session.query(Student).filter(Student.email == "arjun.mehta@college.edu").first()
    if student_to_update:
        student_to_update.enrollment_year = 2024
        session.commit()
        print(f"\nUpdated {student_to_update.first_name}'s enrollment year to {student_to_update.enrollment_year}")

    # 86. DELETE: Remove an enrollment record and verify deletion
    enrollment_to_delete = session.query(Enrollment).filter(Enrollment.enrollment_id == enrollment_4.enrollment_id).first()
    if enrollment_to_delete:
        session.delete(enrollment_to_delete)
        session.commit()
        print(f"\nDeleted Enrollment ID {enrollment_4.enrollment_id}")

    # Verify count
    deleted_check = session.query(Enrollment).filter(Enrollment.enrollment_id == enrollment_4.enrollment_id).first()
    print("Does enrollment exist after delete?", deleted_check is not None)

    session.close()

if __name__ == "__main__":
    run_crud()
