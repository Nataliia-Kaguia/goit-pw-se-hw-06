SELECT s.name AS student_name,
       g.grade,
       g.date_of AS last_lesson_date
FROM grades g
JOIN students s ON g.student_id = s.id
WHERE s.group_id = 1
  AND g.subject_id = 3
  AND g.date_of = (
      SELECT MAX(date_of)
      FROM grades
      WHERE subject_id = 3
  );
