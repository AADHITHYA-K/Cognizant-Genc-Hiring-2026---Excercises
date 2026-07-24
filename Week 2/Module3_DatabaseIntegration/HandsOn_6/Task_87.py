# Hands-On: 6
# Task: 87

"""
N+1 Query Resolution Analysis:
- In Task 2 (Step 84), fetching all enrollments and printing the student's name and course name
  triggers the N+1 SELECT problem:
    - 1 Query: SELECT * FROM enrollments;
    - N Queries: For each of the 4 enrollments, 2 separate queries are issued to fetch student and course details.
    - Total SQL Queries issued = 1 + 2 * 4 = 9 queries.

- In this script (Step 88), using joinedload:
    - 1 Query: SELECT enrollments.*, students.*, courses.* FROM enrollments 
               LEFT OUTER JOIN students ON ... LEFT OUTER JOIN courses ON ...
    - All related data is loaded in a single query via database SQL JOINs.
    - Total SQL Queries issued = 1 query.

Django ORM equivalent (Step 91 Bonus):
    Enrollment.objects.select_related('student', 'course').all()
"""

import sys
import os
from sqlalchemy.orm import joinedload

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from Task_75 import engine, SessionLocal, Enrollment

def run_eager_loading():
    session = SessionLocal()

    print("\n--- Eager Loading using joinedload (1 Query) ---")
    # 88. Rewrite query using joinedload
    enrollments = session.query(Enrollment).options(
        joinedload(Enrollment.student),
        joinedload(Enrollment.course)
    ).all()

    for e in enrollments:
        print(f"Enrollment ID: {e.enrollment_id} | Student: {e.student.first_name} {e.student.last_name} | Course: {e.course.course_name}")

    session.close()

if __name__ == "__main__":
    run_eager_loading()
