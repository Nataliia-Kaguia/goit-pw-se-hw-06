SELECT s.id,
       s.name AS student_name,
       ROUND(AVG(g.grade), 2) AS avg_grade
FROM grades g
JOIN students s ON g.student_id = s.id
WHERE g.subject_id = 3
GROUP BY s.id, s.name
ORDER BY avg_grade DESC
LIMIT 1;
