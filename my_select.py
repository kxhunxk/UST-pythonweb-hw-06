"""Database query functions (select_1 … select_10) for the university DB."""

from sqlalchemy import func, desc

from database import SessionLocal
from models import Grade, Group, Student, Subject


def select_1():
    """Find 5 students with the highest average grade across all subjects."""
    session = SessionLocal()
    try:
        result = (
            session.query(
                Student.fullname, func.avg(Grade.grade).label("avg_grade")
            )
            .join(Grade)
            .group_by(Student.id, Student.fullname)
            .order_by(desc("avg_grade"))
            .limit(5)
            .all()
        )
        return result
    finally:
        session.close()


def select_2(subject_id: int):
    """Find the student with the highest average grade for a given subject."""
    session = SessionLocal()
    try:
        result = (
            session.query(
                Student.fullname, func.avg(Grade.grade).label("avg_grade")
            )
            .join(Grade)
            .filter(Grade.subject_id == subject_id)
            .group_by(Student.id, Student.fullname)
            .order_by(desc("avg_grade"))
            .first()
        )
        return result
    finally:
        session.close()


def select_3(subject_id: int):
    """Find the average grade per group for a given subject."""
    session = SessionLocal()
    try:
        result = (
            session.query(Group.name, func.avg(Grade.grade).label("avg_grade"))
            .join(Student, Student.group_id == Group.id)
            .join(Grade, Grade.student_id == Student.id)
            .filter(Grade.subject_id == subject_id)
            .group_by(Group.id, Group.name)
            .all()
        )
        return result
    finally:
        session.close()


def select_4():
    """Find the overall average grade across the entire grades table."""
    session = SessionLocal()
    try:
        result = session.query(
            func.avg(Grade.grade).label("avg_grade")
        ).scalar()
        return result
    finally:
        session.close()


def select_5(teacher_id: int):
    """Find the courses taught by a given teacher."""
    session = SessionLocal()
    try:
        result = (
            session.query(Subject.name)
            .filter(Subject.teacher_id == teacher_id)
            .all()
        )
        return result
    finally:
        session.close()


def select_6(group_id: int):
    """Find the list of students in a given group."""
    session = SessionLocal()
    try:
        result = (
            session.query(Student.fullname)
            .filter(Student.group_id == group_id)
            .order_by(Student.fullname)
            .all()
        )
        return result
    finally:
        session.close()


def select_7(group_id: int, subject_id: int):
    """Find the grades of students in a given group for a given subject."""
    session = SessionLocal()
    try:
        result = (
            session.query(Student.fullname, Grade.grade, Grade.date_of)
            .join(Grade, Grade.student_id == Student.id)
            .filter(
                Student.group_id == group_id, Grade.subject_id == subject_id
            ).order_by(Student.fullname)
            .all()
        )
        return result
    finally:
        session.close()


def select_8(teacher_id: int):
    """Find the average grade given by a teacher across their subjects."""
    session = SessionLocal()
    try:
        result = (
            session.query(func.avg(Grade.grade).label("avg_grade"))
            .join(Subject, Subject.id == Grade.subject_id)
            .filter(Subject.teacher_id == teacher_id)
            .scalar()
        )
        return result
    finally:
        session.close()


def select_9(student_id: int):
    """Find the list of courses attended by a given student."""
    session = SessionLocal()
    try:
        result = (
            session.query(Subject.name)
            .join(Grade, Grade.subject_id == Subject.id)
            .filter(Grade.student_id == student_id)
            .distinct()
            .all()
        )
        return result
    finally:
        session.close()


def select_10(student_id: int, teacher_id: int):
    """Find the courses taught by a given teacher to a given student."""
    session = SessionLocal()
    try:
        result = (
            session.query(Subject.name)
            .join(Grade, Grade.subject_id == Subject.id)
            .filter(
                Grade.student_id == student_id,
                Subject.teacher_id == teacher_id
            ).distinct()
            .all()
        )
        return result
    finally:
        session.close()


if __name__ == "__main__":
    print("select_1:", select_1())
    print("select_2(1):", select_2(1))
    print("select_3(1):", select_3(1))
    print("select_4:", select_4())
    print("select_5(1):", select_5(1))
    print("select_6(1):", select_6(1))
    print("select_7(1, 1):", select_7(1, 1))
    print("select_8(1):", select_8(1))
    print("select_9(1):", select_9(1))
    print("select_10(1, 1):", select_10(1, 1))
