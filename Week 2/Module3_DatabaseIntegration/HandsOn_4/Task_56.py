# Hands-On: 4
# Task: 56

import sqlite3
import time

def setup_in_memory_db():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE departments (
            department_id INTEGER PRIMARY KEY AUTOINCREMENT,
            dept_name TEXT NOT NULL,
            head_of_dept TEXT,
            budget REAL
        )
    """)

    cursor.execute("""
        CREATE TABLE students (
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            date_of_birth TEXT,
            department_id INTEGER,
            enrollment_year INTEGER,
            FOREIGN KEY (department_id) REFERENCES departments(department_id)
        )
    """)

    cursor.execute("""
        CREATE TABLE courses (
            course_id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_name TEXT NOT NULL,
            course_code TEXT UNIQUE,
            credits INTEGER,
            department_id INTEGER,
            FOREIGN KEY (department_id) REFERENCES departments(department_id)
        )
    """)

    cursor.execute("""
        CREATE TABLE enrollments (
            enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            course_id INTEGER,
            enrollment_date TEXT,
            grade TEXT,
            FOREIGN KEY (student_id) REFERENCES students(student_id),
            FOREIGN KEY (course_id) REFERENCES courses(course_id)
        )
    """)

    cursor.execute("INSERT INTO departments (dept_name, head_of_dept, budget) VALUES ('Computer Science', 'Dr. Ramesh Kumar', 850000.00)")
    cursor.execute("INSERT INTO departments (dept_name, head_of_dept, budget) VALUES ('Electronics', 'Dr. Priya Nair', 620000.00)")

    students_data = [
        ("Arjun", "Mehta", "arjun.mehta@college.edu", "2003-04-12", 1, 2022),
        ("Priya", "Suresh", "priya.suresh@college.edu", "2003-07-25", 1, 2022),
        ("Rohan", "Verma", "rohan.verma@college.edu", "2002-11-08", 2, 2021),
        ("Sneha", "Patel", "sneha.patel@college.edu", "2004-01-30", 2, 2023),
        ("Vikram", "Das", "vikram.das@college.edu", "2003-09-14", 1, 2022),
        ("Kavya", "Menon", "kavya.menon@college.edu", "2002-05-17", 2, 2021),
        ("Aditya", "Singh", "aditya.singh@college.edu", "2004-03-22", 2, 2023),
        ("Deepika", "Rao", "deepika.rao@college.edu", "2003-08-09", 1, 2022),
    ]
    cursor.executemany("INSERT INTO students (first_name, last_name, email, date_of_birth, department_id, enrollment_year) VALUES (?, ?, ?, ?, ?, ?)", students_data)

    cursor.execute("INSERT INTO courses (course_name, course_code, credits, department_id) VALUES ('Data Structures & Algorithms', 'CS101', 4, 1)")
    cursor.execute("INSERT INTO courses (course_name, course_code, credits, department_id) VALUES ('Database Management Systems', 'CS102', 3, 1)")

    enrollments_data = [
        (1, 1, "2022-07-01", "A"),
        (1, 2, "2022-07-01", "B"),
        (2, 1, "2022-07-01", "B"),
        (2, 2, "2022-07-01", "A"),
        (3, 1, "2021-07-01", "A"),
        (4, 2, "2023-07-01", "C"),
        (5, 1, "2022-07-01", "B"),
        (5, 2, "2022-07-01", "A"),
        (6, 1, "2021-07-01", "B"),
        (7, 2, "2023-07-01", "A"),
        (8, 1, "2022-07-01", "A"),
        (8, 2, "2022-07-01", "B"),
    ]
    cursor.executemany("INSERT INTO enrollments (student_id, course_id, enrollment_date, grade) VALUES (?, ?, ?, ?)", enrollments_data)

    conn.commit()
    return conn


def run_n_plus_one_simulation(conn):
    cursor = conn.cursor()
    query_count = 0
    start_time = time.perf_counter()

    # Step 56: Fetch all enrollments (1 query)
    cursor.execute("SELECT * FROM enrollments")
    enrollments = cursor.fetchall()
    query_count += 1

    results = []
    # For each enrollment, issue a separate select to fetch the student's name (N queries)
    for enrollment in enrollments:
        student_id = enrollment[1]
        cursor.execute("SELECT first_name, last_name FROM students WHERE student_id = ?", (student_id,))
        student = cursor.fetchone()
        query_count += 1
        student_name = f"{student[0]} {student[1]}"
        results.append((enrollment[0], student_name, enrollment[4]))

    duration = time.perf_counter() - start_time
    print(f"--- N+1 Method ---")
    print(f"Total Queries Executed: {query_count}")
    print(f"Time Taken: {duration * 1000:.4f} ms")
    return query_count, duration


def run_optimized_simulation(conn):
    cursor = conn.cursor()
    query_count = 0
    start_time = time.perf_counter()

    # Step 57: Fetch all enrollments with student name in one JOIN query (1 query)
    cursor.execute("""
        SELECT e.enrollment_id, s.first_name || ' ' || s.last_name, e.grade 
        FROM enrollments e 
        JOIN students s ON e.student_id = s.student_id
    """)
    results = cursor.fetchall()
    query_count += 1

    duration = time.perf_counter() - start_time
    print(f"--- Optimized JOIN Method ---")
    print(f"Total Queries Executed: {query_count}")
    print(f"Time Taken: {duration * 1000:.4f} ms")
    return query_count, duration


if __name__ == "__main__":
    conn = setup_in_memory_db()
    n_queries, n_time = run_n_plus_one_simulation(conn)
    opt_queries, opt_time = run_optimized_simulation(conn)
    conn.close()

# 59. Analysis:
# In a real-world application with 10,000 enrollments:
# The N+1 approach would execute 10,001 queries in total (1 query to fetch enrollments + 10,000 separate queries to fetch student names).
# This results in 10,000 extra database round-trips compared to the optimized approach, which performs only 1 query using a JOIN.
