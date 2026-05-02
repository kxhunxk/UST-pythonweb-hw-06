"""SQLAlchemy ORM models for the university database."""

from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from sqlalchemy.orm import relationship, declarative_base

Base = declarative_base()


class Group(Base):
    """Student group (e.g. Group-01)."""

    __tablename__ = "groups"

    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False, unique=True)

    students = relationship("Student", back_populates="group")


class Teacher(Base):
    """University teacher who delivers subjects."""

    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True)
    fullname = Column(String(150), nullable=False)

    subjects = relationship("Subject", back_populates="teacher")


class Subject(Base):
    """Academic subject associated with a teacher."""

    __tablename__ = "subjects"

    id = Column(Integer, primary_key=True)
    name = Column(String(150), nullable=False)
    teacher_id = Column(
        Integer, ForeignKey("teachers.id", ondelete="SET NULL"), nullable=True
    )

    teacher = relationship("Teacher", back_populates="subjects")
    grades = relationship("Grade", back_populates="subject")


class Student(Base):
    """Student enrolled in a group."""

    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    fullname = Column(String(150), nullable=False)
    group_id = Column(
        Integer, ForeignKey("groups.id", ondelete="SET NULL"), nullable=True
    )

    group = relationship("Group", back_populates="students")
    grades = relationship("Grade", back_populates="student")


class Grade(Base):
    """Grade received by a student for a subject on a specific date."""

    __tablename__ = "grades"

    id = Column(Integer, primary_key=True)
    student_id = Column(
        Integer, ForeignKey("students.id", ondelete="CASCADE"), nullable=False
    )
    subject_id = Column(
        Integer, ForeignKey("subjects.id", ondelete="CASCADE"), nullable=False
    )
    grade = Column(Float, nullable=False)
    date_of = Column(Date, nullable=False)

    student = relationship("Student", back_populates="grades")
    subject = relationship("Subject", back_populates="grades")
