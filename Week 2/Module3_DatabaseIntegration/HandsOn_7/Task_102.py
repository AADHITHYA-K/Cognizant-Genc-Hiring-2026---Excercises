# Hands-On: 7
# Task: 102

import os
import sys
import subprocess
import shutil

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

def run_cmd(command, cwd):
    print(f"\nExecuting: {command}")
    res = subprocess.run(command, shell=True, capture_output=True, text=True, cwd=cwd)
    print(res.stdout)
    if res.stderr:
        print(res.stderr)
    return res.returncode == 0

def simulate_incremental_migrations_and_rollback():
    base_dir = r"c:\Users\LENOVO\Desktop\Week 2\Module3_DatabaseIntegration"
    h6_dir = os.path.join(base_dir, "HandsOn_6")
    models_path = os.path.join(h6_dir, "Task_75.py")
    backup_path = os.path.join(h6_dir, "Task_75_backup.py")

    # Backup the full models file first
    shutil.copyfile(models_path, backup_path)

    try:
        # Write Baseline models: No is_active in Student, No CourseSchedule table
        baseline_models = """# Hands-On: 6
# Task: 75

from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Date, Numeric
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

DATABASE_URL = "sqlite:///college_db_migration.db"
engine = create_engine(DATABASE_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class Department(Base):
    __tablename__ = "departments"

    department_id = Column(Integer, primary_key=True, index=True)
    dept_name = Column(String(100), nullable=False)
    head_of_dept = Column(String(100), nullable=True)
    budget = Column(Numeric(12, 2), nullable=True)

    students = relationship("Student", back_populates="department")
    courses = relationship("Course", back_populates="department")
    professors = relationship("Professor", back_populates="department")


class Student(Base):
    __tablename__ = "students"

    student_id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    email = Column(String(100), unique=True, nullable=False, index=True)
    date_of_birth = Column(Date, nullable=True)
    department_id = Column(Integer, ForeignKey("departments.department_id", ondelete="SET NULL"), nullable=True)
    enrollment_year = Column(Integer, nullable=True)

    department = relationship("Department", back_populates="students")
    enrollments = relationship("Enrollment", back_populates="student", cascade="all, delete-orphan")


class Course(Base):
    __tablename__ = "courses"

    course_id = Column(Integer, primary_key=True, index=True)
    course_name = Column(String(150), nullable=False)
    course_code = Column(String(20), unique=True, nullable=False, index=True)
    credits = Column(Integer, nullable=True)
    department_id = Column(Integer, ForeignKey("departments.department_id", ondelete="SET NULL"), nullable=True)
    max_seats = Column(Integer, default=60, nullable=False)

    department = relationship("Department", back_populates="courses")
    enrollments = relationship("Enrollment", back_populates="student", cascade="all, delete-orphan")


class Enrollment(Base):
    __tablename__ = "enrollments"

    enrollment_id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.student_id", ondelete="CASCADE"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.course_id", ondelete="CASCADE"), nullable=False)
    enrollment_date = Column(Date, nullable=True)
    grade = Column(String(2), nullable=True)

    student = relationship("Student", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")


class Professor(Base):
    __tablename__ = "professors"

    professor_id = Column(Integer, primary_key=True, index=True)
    prof_name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=True)
    department_id = Column(Integer, ForeignKey("departments.department_id", ondelete="SET NULL"), nullable=True)
    salary = Column(Numeric(10, 2), nullable=True)

    department = relationship("Department", back_populates="professors")
"""

        with open(models_path, "w") as f:
            f.write(baseline_models)

        # Run Task_95.py to recreate initial migration using Baseline models
        sys.path.append(os.path.join(base_dir, "HandsOn_7"))
        import Task_95
        Task_95.configure_alembic()

        # Step 98: Modify models.py to add is_active to Student
        with open(models_path, "r") as f:
            lines = f.read().splitlines()

        for idx, line in enumerate(lines):
            if "enrollment_year = Column(Integer, nullable=True)" in line:
                lines.insert(idx + 1, "    is_active = Column(Boolean, default=True, nullable=False)")
                break

        # Also add Boolean to imports
        lines[3] = "from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Date, Numeric, Boolean"

        with open(models_path, "w") as f:
            f.write("\n".join(lines))

        # Step 99: Run alembic revision --autogenerate -m "add is_active to students"
        run_cmd('alembic revision --autogenerate -m "add is_active to students"', base_dir)

        # Apply the revision to database to keep target database up to date
        run_cmd("alembic upgrade head", base_dir)

        # Step 102: Modify models.py to add CourseSchedule table
        schedule_class = """
class CourseSchedule(Base):
    __tablename__ = "course_schedules"

    schedule_id = Column(Integer, primary_key=True, index=True)
    course_id = Column(Integer, ForeignKey("courses.course_id", ondelete="CASCADE"), nullable=False)
    day_of_week = Column(String(15), nullable=False)
    start_time = Column(String(10), nullable=False)
    end_time = Column(String(10), nullable=False)

    course = relationship("Course", back_populates="schedules")
"""
        with open(models_path, "r") as f:
            content = f.read()

        # Append relationships and classes
        content += schedule_class
        content = content.replace(
            "enrollments = relationship(\"Enrollment\", back_populates=\"student\", cascade=\"all, delete-orphan\")",
            "enrollments = relationship(\"Enrollment\", back_populates=\"course\", cascade=\"all, delete-orphan\")\n    schedules = relationship(\"CourseSchedule\", back_populates=\"course\", cascade=\"all, delete-orphan\")"
        )

        with open(models_path, "w") as f:
            f.write(content)

        # Run alembic revision --autogenerate -m "add CourseSchedule table"
        run_cmd('alembic revision --autogenerate -m "add CourseSchedule table"', base_dir)

        # Step 101/102: Apply with alembic upgrade head
        run_cmd("alembic upgrade head", base_dir)

        # Step 103: Run alembic history --verbose to verify full chain
        run_cmd("alembic history --verbose", base_dir)

        # Step 104-105: Roll back one step using alembic downgrade -1
        print("\n--- Step 104/105: Rolling back one step (downgrade -1) ---")
        run_cmd("alembic downgrade -1", base_dir)

        # Step 106: Roll back all the way to base
        print("\n--- Step 106: Rolling back to base (downgrade base) ---")
        run_cmd("alembic downgrade base", base_dir)

        # Step 107: Re-apply all migrations to head
        print("\n--- Step 107: Re-applying all migrations to head ---")
        run_cmd("alembic upgrade head", base_dir)

    finally:
        # Restore full models file at the end
        if os.path.exists(backup_path):
            shutil.copyfile(backup_path, models_path)
            os.remove(backup_path)

if __name__ == "__main__":
    simulate_incremental_migrations_and_rollback()
