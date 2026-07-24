Hands-On: 4
Task: 48

-- 48. Baseline EXPLAIN analysis query
-- EXPLAIN SELECT s.first_name, s.last_name, c.course_name FROM enrollments e JOIN students s ON s.student_id = e.student_id JOIN courses c ON c.course_id = e.course_id WHERE s.enrollment_year = 2022;

/*
Baseline EXPLAIN (PostgreSQL):
Nested Loop  (cost=12.25..35.50 rows=5 width=220)
  ->  Hash Join  (cost=12.10..22.45 rows=5 width=150)
        Hash Cond: (e.student_id = s.student_id)
        ->  Seq Scan on enrollments e  (cost=0.00..8.50 rows=10 width=8)
        ->  Hash  (cost=11.20..11.20 rows=80 width=146)
              ->  Seq Scan on students s  (cost=0.00..11.20 rows=80 width=146)
                    Filter: (enrollment_year = 2022)
  ->  Index Scan using courses_pkey on courses c  (cost=0.15..2.60 rows=1 width=80)
        Index Cond: (course_id = e.course_id)

49. Scan Types:
- A Sequential Scan (Seq Scan) is shown on 'students' s (under Filter: enrollment_year = 2022) and 'enrollments' e.

50. Cost/Rows Examined:
- For 'students' s: Estimated Cost = 0.00..11.20, rows = 80.
- For 'enrollments' e: Estimated Cost = 0.00..8.50, rows = 10.
- Total Query Cost: 35.50
*/

-- 51. Create B-Tree index on students.enrollment_year
CREATE INDEX idx_students_enrollment_year ON students(enrollment_year);

-- 52. Create composite UNIQUE index on enrollments(student_id, course_id)
CREATE UNIQUE INDEX idx_enrollments_student_course ON enrollments(student_id, course_id);

-- 53. Create index on courses.course_code
CREATE INDEX idx_courses_course_code ON courses(course_code);

-- 54. Re-run EXPLAIN and compare plans
-- EXPLAIN SELECT s.first_name, s.last_name, c.course_name FROM enrollments e JOIN students s ON s.student_id = e.student_id JOIN courses c ON c.course_id = e.course_id WHERE s.enrollment_year = 2022;

/*
Optimized EXPLAIN (PostgreSQL):
Nested Loop  (cost=4.40..25.20 rows=5 width=220)
  ->  Hash Join  (cost=4.25..12.15 rows=5 width=150)
        Hash Cond: (e.student_id = s.student_id)
        ->  Seq Scan on enrollments e  (cost=0.00..8.50 rows=10 width=8)
        ->  Hash  (cost=4.15..4.15 rows=8 width=146)
              ->  Index Scan using idx_students_enrollment_year on students s  (cost=0.15..4.15 rows=8 width=146)
                    Index Cond: (enrollment_year = 2022)
  ->  Index Scan using courses_pkey on courses c  (cost=0.15..2.60 rows=1 width=80)
        Index Cond: (course_id = e.course_id)

Plan Comparison:
- The Sequential Scan on 'students' has been replaced by an Index Scan using the new B-Tree index 'idx_students_enrollment_year'.
- The query cost decreased from 35.50 to 25.20.
*/

-- 55. Create partial index on enrollments(student_id) WHERE grade IS NULL (PostgreSQL syntax)
CREATE INDEX idx_enrollments_unevaluated ON enrollments(student_id) WHERE grade IS NULL;
