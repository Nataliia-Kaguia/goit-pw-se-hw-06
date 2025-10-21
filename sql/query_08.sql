SELECT t.id AS teacher_id,
       t.name AS teacher_name,
       ROUND(AVG(g.grade), 2) AS avg_grade_given
FROM grades g
JOIN subjects sub ON g.subject_id = sub.id
JOIN teachers t ON sub.teacher_id = t.id
WHERE t.id = 2
GROUP BY t.id, t.name;