SELECT s.id AS student_id,
       s.name AS student_name,
       g.grade,
       g.date_of
FROM grades g
JOIN students s ON g.student_id = s.id
WHERE s.group_id = 1
  AND g.subject_id = 3
ORDER BY s.name, g.date_of DESC;