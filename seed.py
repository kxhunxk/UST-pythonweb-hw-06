import random
from datetime import date, timedelta

from faker import Faker

from database import SessionLocal
from models import Grade, Group, Student, Subject, Teacher

fake = Faker()

NUM_GROUPS = 3
NUM_TEACHERS = 4
NUM_SUBJECTS = 7
NUM_STUDENTS = 40
MAX_GRADES_PER_STUDENT = 20


def random_date(start: date, end: date) -> date:
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))


def seed() -> None:
    session = SessionLocal()
    try:
        groups = [Group(name=f"Group-{i + 1:02d}") for i in range(NUM_GROUPS)]
        session.add_all(groups)
        session.flush()

        teachers = [Teacher(fullname=fake.name()) for _ in range(NUM_TEACHERS)]
        session.add_all(teachers)
        session.flush()

        subject_names = [
            "Mathematics",
            "Physics",
            "Chemistry",
            "History",
            "Literature",
            "Computer Science",
            "Biology",
        ][:NUM_SUBJECTS]
        subjects = [
            Subject(name=name, teacher=random.choice(teachers))
            for name in subject_names
        ]
        session.add_all(subjects)
        session.flush()

        students = [
            Student(fullname=fake.name(), group=random.choice(groups))
            for _ in range(NUM_STUDENTS)
        ]
        session.add_all(students)
        session.flush()

        start_date = date(2024, 9, 1)
        end_date = date(2025, 6, 30)

        grades = []
        for student in students:
            num_grades = random.randint(10, MAX_GRADES_PER_STUDENT)
            sampled_subjects = random.choices(subjects, k=num_grades)
            for subject in sampled_subjects:
                grades.append(
                    Grade(
                        student=student,
                        subject=subject,
                        grade=round(random.uniform(60.0, 100.0), 2),
                        date_of=random_date(start_date, end_date),
                    )
                )

        session.add_all(grades)
        session.commit()
        print(
            f"Seeded: {NUM_GROUPS} groups, {NUM_TEACHERS} teachers, "
            f"{NUM_SUBJECTS} subjects, {NUM_STUDENTS} students, "
            f"{len(grades)} grades."
        )
    except Exception as exc:
        session.rollback()
        raise exc
    finally:
        session.close()


if __name__ == "__main__":
    seed()
