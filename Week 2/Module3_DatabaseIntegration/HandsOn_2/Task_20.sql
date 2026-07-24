Hands-On: 2
Task: 20

-- 20. Retrieve all students enrolled in 2022, ordered by last_name alphabetically
SELECT * FROM students 
WHERE enrollment_year = 2022 
ORDER BY last_name ASC;

-- 21. Find all courses with more than 3 credits, sorted by credits descending
SELECT * FROM courses 
WHERE credits > 3 
ORDER BY credits DESC;

-- 22. List all professors whose salary is between 80,000 and 95,000
SELECT * FROM professors 
WHERE salary BETWEEN 80000.00 AND 95000.00;

-- 23. Find all students whose email ends with '@college.edu' using the LIKE operator
SELECT * FROM students 
WHERE email LIKE '%@college.edu';

-- 24. Count the total number of students per enrollment_year
SELECT enrollment_year, COUNT(*) AS student_count 
FROM students 
GROUP BY enrollment_year 
ORDER BY enrollment_year;
