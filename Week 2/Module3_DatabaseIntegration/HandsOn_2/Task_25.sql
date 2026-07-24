Hands-On: 2
Task: 25

-- 25. List each student's full name alongside the name of their department
SELECT CONCAT(s.first_name, ' ', s.last_name) AS full_name, d.dept_name 
FROM students s
INNER JOIN departments d ON s.department_id = d.department_id;

-- 26. Show each enrollment along with the student's name and the course name
SELECT e.enrollment_id, CONCAT(s.first_name, ' ', s.last_name) AS student_name, c.course_name, e.enrollment_date, e.grade
FROM enrollments e
INNER JOIN students s ON e.student_id = s.student_id
INNER JOIN courses c ON e.course_id = c.course_id;

-- 27. Find all students who are NOT enrolled in any course using LEFT JOIN and WHERE ... IS NULL
SELECT s.student_id, CONCAT(s.first_name, ' ', s.last_name) AS student_name, s.email
FROM students s
LEFT JOIN enrollments e ON s.student_id = e.student_id
WHERE e.enrollment_id IS NULL;

-- 28. Display every course along with the number of students enrolled in it (including 0 enrollment courses)
SELECT c.course_id, c.course_name, c.course_code, COUNT(e.enrollment_id) AS student_count
FROM courses c
LEFT JOIN enrollments e ON c.course_id = e.course_id
GROUP BY c.course_id, c.course_name, c.course_code
ORDER BY student_count DESC;

-- 29. List each department along with its professors and their salaries (including departments with no professors yet)
SELECT d.dept_name, d.head_of_dept, p.prof_name, p.salary
FROM departments d
LEFT JOIN professors p ON d.department_id = p.department_id
ORDER BY d.dept_name;
