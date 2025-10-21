SELECT sub.id AS subject_id,
       sub.name AS subject_name
FROM subjects sub
WHERE sub.teacher_id = 2
ORDER BY sub.name;
