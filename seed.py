import sqlite3
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

NUM_GROUPS = 3
NUM_TEACHERS = 4
NUM_SUBJECTS = 6
NUM_STUDENTS = 40
MAX_GRADES_PER_STUDENT = 20


def seed_db():
    with sqlite3.connect("university.db") as con:
        cur = con.cursor()

        # Додаємо групи
        groups = [f"Group {i+1}" for i in range(NUM_GROUPS)]
        cur.executemany("INSERT INTO groups (name) VALUES (?)", [(g,) for g in groups])

        # Додаємо викладачів
        teachers = [fake.name() for _ in range(NUM_TEACHERS)]
        cur.executemany("INSERT INTO teachers (name) VALUES (?)", [(t,) for t in teachers])

        # Додаємо предмети
        subjects = [f"Subject {i+1}" for i in range(NUM_SUBJECTS)]
        teacher_ids = [i + 1 for i in range(NUM_TEACHERS)]
        cur.executemany("INSERT INTO subjects (name, teacher_id) VALUES (?, ?)", 
                        [(subj, random.choice(teacher_ids)) for subj in subjects])

        # Додаємо студентів
        group_ids = [i + 1 for i in range(NUM_GROUPS)]
        students = [(fake.name(), random.choice(group_ids)) for _ in range(NUM_STUDENTS)]
        cur.executemany("INSERT INTO students (name, group_id) VALUES (?, ?)", students)

        # Додаємо оцінки
        student_ids = [i + 1 for i in range(NUM_STUDENTS)]
        subject_ids = [i + 1 for i in range(NUM_SUBJECTS)]

        grades = []
        for student in student_ids:
            for _ in range(random.randint(10, MAX_GRADES_PER_STUDENT)):
                grade = random.randint(1, 12)
                subject = random.choice(subject_ids)
                date_of = (datetime.now() - timedelta(days=random.randint(1, 100))).strftime("%Y-%m-%d")
                grades.append((student, subject, grade, date_of))

        cur.executemany(
            "INSERT INTO grades (student_id, subject_id, grade, date_of) VALUES (?, ?, ?, ?)",
            grades
        )

        con.commit()


if __name__ == "__main__":
    seed_db()
    print("Базу даних успішно заповнено випадковими даними!")
