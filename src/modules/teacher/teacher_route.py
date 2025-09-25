from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.modules.teacher.dto.create_teacher_dto import TeacherCreateDTO
from src.modules.teacher.teacher_service import get_teachers, create_teacher
from src.db.database import get_db

router = APIRouter(prefix="/teachers", tags=["teachers"])


@router.get("/")
def read_teachers(db: Session = Depends(get_db)):
    return get_teachers(db)


@router.post("/")
def add_teacher(dto: TeacherCreateDTO, db: Session = Depends(get_db)):
    return create_teacher(db, dto)
