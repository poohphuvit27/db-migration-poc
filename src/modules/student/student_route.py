from http.client import HTTPException
from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.orm import Session
from src.modules.student.dto.response_student_dto import StudentResponseDTO
from src.modules.student.dto.create_student_dto import StudentCreateDTO
from src.modules.student.student_service import (
    create_students_from_file,
    get_students,
    create_student,
    update_student,
)
from src.db.database import get_db
from src.modules.student.dto.update_student_dto import StudentUpdateDTO


router = APIRouter(prefix="/students", tags=["students"])


@router.get("/")
def read_students(db: Session = Depends(get_db)):
    return get_students(db)


@router.post("/")
def add_student(dto: StudentCreateDTO, db: Session = Depends(get_db)):
    return create_student(db, dto)


@router.put("/{id}")
def edit_student(id: int, dto: StudentUpdateDTO, db: Session = Depends(get_db)):
    updated = update_student(db, id, dto)
    if not updated:
        raise HTTPException(status_code=404, detail="Student not found")
    return updated


@router.post("/bulk-create", response_model=list[StudentResponseDTO])
async def bulk_create_students(
    file: UploadFile = File(...), db: Session = Depends(get_db)
):
    if file.content_type != "text/plain":
        raise HTTPException(status_code=400, detail="Only .txt files are supported")

    created = create_students_from_file(file, db)
    return created
