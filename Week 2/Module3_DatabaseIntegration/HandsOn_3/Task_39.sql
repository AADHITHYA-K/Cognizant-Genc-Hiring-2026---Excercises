Hands-On: 3
Task: 39

-- 39. Create vw_student_enrollment_summary
CREATE OR REPLACE VIEW vw_student_enrollment_summary AS
SELECT 
    s.student_id,
    CONCAT(s.first_name, ' ', s.last_name) AS student_name,
    d.dept_name,
    COUNT(e.enrollment_id) AS courses_enrolled,
    ROUND(AVG(
        CASE e.grade 
            WHEN 'A' THEN 4.0 
            WHEN 'B' THEN 3.0 
            WHEN 'C' THEN 2.0 
            WHEN 'D' THEN 1.0 
            WHEN 'F' THEN 0.0 
            ELSE NULL 
        END
    ), 2) AS gpa
FROM students s
INNER JOIN departments d ON s.department_id = d.department_id
LEFT JOIN enrollments e ON s.student_id = e.student_id
GROUP BY s.student_id, s.first_name, s.last_name, d.dept_name;

-- 40. Create vw_course_stats
CREATE OR REPLACE VIEW vw_course_stats AS
SELECT 
    c.course_name,
    c.course_code,
    COUNT(e.enrollment_id) AS total_enrollments,
    ROUND(AVG(
        CASE e.grade 
            WHEN 'A' THEN 4.0 
            WHEN 'B' THEN 3.0 
            WHEN 'C' THEN 2.0 
            WHEN 'D' THEN 1.0 
            WHEN 'F' THEN 0.0 
            ELSE NULL 
        END
    ), 2) AS avg_gpa
FROM courses c
LEFT JOIN enrollments e ON c.course_id = e.course_id
GROUP BY c.course_id, c.course_name, c.course_code;

-- 41. Query vw_student_enrollment_summary to find students with GPA > 3.0
SELECT * FROM vw_student_enrollment_summary WHERE gpa > 3.0;

-- 42. Attempt to UPDATE a row through vw_student_enrollment_summary (Documented Analysis)
-- Attempting to run: UPDATE vw_student_enrollment_summary SET gpa = 3.5 WHERE student_id = 1;
-- Output/Error: View update fails.
-- Explanation: Multi-table views that contain aggregations (like COUNT, AVG), GROUP BY, JOINs, or 
-- CASE expressions are not updatable because the database engine cannot map updates to a single row 
-- of a physical database table unambiguously.

-- 43. DROP both views and recreate a view WITH CHECK OPTION
DROP VIEW IF EXISTS vw_student_enrollment_summary;
DROP VIEW IF EXISTS vw_course_stats;

CREATE OR REPLACE VIEW vw_student_2022_subset AS
SELECT student_id, first_name, last_name, email, department_id, enrollment_year
FROM students
WHERE enrollment_year = 2022
WITH CHECK OPTION;
