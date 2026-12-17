SELECT 
    s.student_id, 
    s.student_name, 
    sj.subject_name,
    COUNT(e.subject_name) AS attended_exams
FROM students s
CROSS JOIN subjects sj
LEFT JOIN examinations e
ON s.student_id = e.student_id AND e.subject_name = sj.subject_name
GROUP BY s.student_id, sj.subject_name
ORDER BY student_id ASC, subject_name ASC