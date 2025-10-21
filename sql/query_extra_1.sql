SELECT t.name AS teacher_name,
       s.name AS student_name,
       ROUND(AVG(g.grade), 2) AS average_grade
FROM grades g
JOIN subjects sub ON g.subject_id = sub.id
JOIN teachers t ON sub.teacher_id = t.id
JOIN students s ON g.student_id = s.id
WHERE t.id = 2 AND s.id = 1
GROUP BY t.id, s.id;
