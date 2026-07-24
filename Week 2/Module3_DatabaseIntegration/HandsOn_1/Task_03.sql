Hands-On: 1
Task: 03

-- 10. Add phone_number VARCHAR(15) to students table
ALTER TABLE students ADD COLUMN phone_number VARCHAR(15);

-- 11. Add max_seats INT DEFAULT 60 to courses table
ALTER TABLE courses ADD COLUMN max_seats INT DEFAULT 60;

-- 12. Add CHECK constraint to enrollments grade (A, B, C, D, F, or NULL)
ALTER TABLE enrollments ADD CONSTRAINT chk_grade CHECK (grade IN ('A', 'B', 'C', 'D', 'F') OR grade IS NULL);

-- 13. Rename hod_name to head_of_dept in departments table
ALTER TABLE departments RENAME COLUMN hod_name TO head_of_dept;

-- 14. Drop the phone_number column from students table
ALTER TABLE students DROP COLUMN phone_number;
