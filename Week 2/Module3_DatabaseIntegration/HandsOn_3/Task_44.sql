Hands-On: 3
Task: 44

-- Create department_transfer_log table for tracking transfers
CREATE TABLE IF NOT EXISTS department_transfer_log (
    log_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    old_department_id INT,
    new_department_id INT,
    transfer_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 44. Stored procedure sp_enroll_student
DELIMITER $$
CREATE PROCEDURE sp_enroll_student(
    IN p_student_id INT,
    IN p_course_id INT,
    IN p_enrollment_date DATE
)
BEGIN
    IF EXISTS (
        SELECT 1 
        FROM enrollments 
        WHERE student_id = p_student_id AND course_id = p_course_id
    ) THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Duplicate Enrollment Error: Student already enrolled in this course';
    ELSE
        INSERT INTO enrollments (student_id, course_id, enrollment_date, grade)
        VALUES (p_student_id, p_course_id, p_enrollment_date, NULL);
    END IF;
END$$
DELIMITER ;

-- 45. Stored procedure sp_transfer_student
DELIMITER $$
CREATE PROCEDURE sp_transfer_student(
    IN p_student_id INT,
    IN p_new_dept_id INT
)
BEGIN
    DECLARE v_old_dept_id INT;
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        RESIGNAL;
    END;

    START TRANSACTION;

    SELECT department_id INTO v_old_dept_id 
    FROM students 
    WHERE student_id = p_student_id;

    IF v_old_dept_id IS NULL THEN
        SIGNAL SQLSTATE '45000'
        SET MESSAGE_TEXT = 'Student ID not found';
    END IF;

    UPDATE students 
    SET department_id = p_new_dept_id 
    WHERE student_id = p_student_id;

    INSERT INTO department_transfer_log (student_id, old_department_id, new_department_id)
    VALUES (p_student_id, v_old_dept_id, p_new_dept_id);

    COMMIT;
END$$
DELIMITER ;

-- 46. Transaction test script (Manually introducing invalid foreign key to verify rollback)
/*
-- Call with invalid department ID 9999 to trigger foreign key constraint failure
-- Verification will show that the student's department_id remains unchanged (is not updated to 9999) 
-- and no log record is written.
CALL sp_transfer_student(1, 9999);
*/

-- 47. Savepoint transaction test script
/*
START TRANSACTION;

-- Insert first enrollment record (Valid)
INSERT INTO enrollments (student_id, course_id, enrollment_date, grade) 
VALUES (1, 4, '2022-07-01', 'A');

SAVEPOINT first_insert;

-- Attempt to insert second enrollment record with an invalid course_id (will fail)
-- DELIBERATE FAILURE: Course ID 9999 does not exist in courses table
INSERT INTO enrollments (student_id, course_id, enrollment_date, grade) 
VALUES (1, 9999, '2022-07-01', 'A');

-- If failure occurs in script execution, we roll back to the savepoint
ROLLBACK TO SAVEPOINT first_insert;

COMMIT;

-- Verification query (only enrollment in course 4 persists, course 9999 was not saved)
SELECT * FROM enrollments WHERE student_id = 1;
*/
