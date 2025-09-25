from sqlalchemy.orm import Session
from src.db.models.teacher import Teacher
from src.modules.teacher.dto.create_teacher_dto import TeacherCreateDTO


def get_teachers(db: Session):
    return db.query(Teacher).all()


def create_teacher(db: Session, dto: TeacherCreateDTO):
    teacher = Teacher(**dto.model_dump())
    db.add(teacher)
    db.commit()
    db.refresh(teacher)
    return teacher
