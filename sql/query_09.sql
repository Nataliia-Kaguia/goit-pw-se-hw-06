SELECT DISTINCT sub.id AS subject_id,
                sub.name AS subject_name
FROM grades g
JOIN subjects sub ON g.subject_id = sub.id
WHERE g.student_id = 5
ORDER BY sub.name;