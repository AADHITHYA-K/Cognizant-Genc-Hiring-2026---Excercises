Hands-On: 3
Task: 35

-- 35. Find all students enrolled in more courses than the average number of enrollments per student
SELECT s.student_id, s.first_name, s.last_name, COUNT(e.enrollment_id) AS student_enrollments
FROM students s
INNER JOIN enrollments e ON s.student_id = e.student_id
GROUP BY s.student_id, s.first_name, s.last_name
HAVING COUNT(e.enrollment_id) > (
    SELECT AVG(cnt)
    FROM (
        SELECT COUNT(enrollment_id) AS cnt
        FROM enrollments
        GROUP BY student_id
    ) AS temp
)
ORDER BY student_enrollments DESC;

-- 36. List courses in which all enrolled students have received a grade of 'A' (Correlated subquery / NOT EXISTS)
SELECT c.course_id, c.course_name, c.course_code
FROM courses c
WHERE EXISTS (
    SELECT 1 FROM enrollments e WHERE e.course_id = c.course_id
) AND NOT EXISTS (
    SELECT 1 FROM enrollments e 
    WHERE e.course_id = c.course_id AND (e.grade IS NULL OR e.grade != 'A')
);

-- 37. Find the professor with the highest salary in each department using a correlated subquery
SELECT p1.professor_id, p1.prof_name, p1.department_id, p1.salary
FROM professors p1
WHERE p1.salary = (
    SELECT MAX(p2.salary)
    FROM professors p2
    WHERE p2.department_id = p1.department_id
)
ORDER BY p1.department_id;

-- 38. Calculate per-department average salary using derived table, filter where average exceeds 85,000
SELECT d.dept_name, ROUND(dept_avg.avg_salary, 2) AS avg_salary
FROM (
    SELECT department_id, AVG(salary) AS avg_salary
    FROM professors
    GROUP BY department_id
) AS dept_avg
INNER JOIN departments d ON d.department_id = dept_avg.department_id
WHERE dept_avg.avg_salary > 85000.00;
