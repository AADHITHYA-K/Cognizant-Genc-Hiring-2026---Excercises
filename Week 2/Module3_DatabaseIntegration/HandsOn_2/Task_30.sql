Hands-On: 2
Task: 30

-- 30. Calculate the total number of enrollments per course
SELECT c.course_name, COUNT(e.enrollment_id) AS enrollment_count
FROM courses c
LEFT JOIN enrollments e ON c.course_id = e.course_id
GROUP BY c.course_id, c.course_name
ORDER BY enrollment_count DESC;

-- 31. Find the average salary of professors per department, rounded to 2 decimal places
SELECT d.dept_name, ROUND(AVG(p.salary), 2) AS average_salary
FROM departments d
INNER JOIN professors p ON d.department_id = p.department_id
GROUP BY d.department_id, d.dept_name
ORDER BY average_salary DESC;

-- 32. Find all departments where the budget exceeds 600,000
SELECT dept_name, budget 
FROM departments 
WHERE budget > 600000.00;

-- 33. Show the grade distribution for course CS101: count of each grade
SELECT e.grade, COUNT(*) AS grade_count
FROM enrollments e
INNER JOIN courses c ON e.course_id = c.course_id
WHERE c.course_code = 'CS101'
GROUP BY e.grade
ORDER BY e.grade;

-- 34. Using HAVING, list departments where more than 2 students are enrolled across all courses in that department
SELECT d.department_id, d.dept_name, COUNT(e.enrollment_id) AS enrollment_count
FROM departments d
INNER JOIN courses c ON d.department_id = c.department_id
INNER JOIN enrollments e ON c.course_id = e.course_id
GROUP BY d.department_id, d.dept_name
HAVING COUNT(e.enrollment_id) > 2;
