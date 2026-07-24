Hands-On: 1
Task: 02

-- 1NF (First Normal Form) Verification:
-- All columns in the schema hold only atomic, single-valued attributes. Repeating groups or multi-valued attributes (such as storing multiple phone numbers in one column) are not present. Each row is unique and identified by a primary key.
--
-- 2NF (Second Normal Form) Verification:
-- The schema satisfies 1NF. Every non-key column is fully dependent on the entire primary key, rather than a part of it. Since all primary keys in our tables are single-attribute surrogate keys (e.g., student_id, course_id, enrollment_id), partial key dependencies are impossible. For the enrollments table, if it were modeled using a composite key of student_id + course_id, non-key attributes like enrollment_date and grade would be fully dependent on the composite key, keeping it in 2NF.
--
-- 3NF (Third Normal Form) Verification:
-- The schema satisfies 2NF. There are no transitive dependencies, meaning non-key columns are dependent only on the primary key, and not on other non-key columns. For example, storing the department name (dept_name) directly in the students table would introduce a transitive dependency (student_id -> department_id -> dept_name). Storing it in the departments table and using department_id as a foreign key ensures 3NF compliance.
