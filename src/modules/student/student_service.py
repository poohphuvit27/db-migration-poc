from psycopg2 import IntegrityError
from sqlalchemy.orm import Session
from src.db.models.student import Student
from src.modules.student.dto.create_student_dto import StudentCreateDTO
from src.modules.student.dto.update_student_dto import StudentUpdateDTO
import polars as pl
from fastapi import UploadFile

from src.utils.exceptions import AppException


def get_students(db: Session):
    return db.query(Student).all()


def create_student(db: Session, dto: StudentCreateDTO):
    student = Student(**dto.model_dump())
    db.add(student)
    try:
        db.commit()
    except IntegrityError:
        raise AppException(400, "Duplicate entry or constraint violation")

    db.refresh(student)
    return student


def update_student(db: Session, student_id: int, dto: StudentUpdateDTO):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        return None

    for field, value in dto.model_dump(exclude_unset=True).items():
        setattr(student, field, value)

    db.commit()
    db.refresh(student)
    return student


def create_students_from_file(file: UploadFile, db: Session):
    df = pl.read_csv(
        file.file,
        separator="\t",
        has_header=True,
        ignore_errors=True,
        truncate_ragged_lines=True,
    )

    df = df.with_columns(
        [
            pl.col("note").fill_null(""),
            pl.col("age").cast(pl.Int32),
            pl.col("name").str.strip_chars(),
        ]
    )

    students = [Student(**row) for row in df.iter_rows(named=True)]

    db.add_all(students)
    db.commit()
    return students
