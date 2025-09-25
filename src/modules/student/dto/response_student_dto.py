from pydantic import BaseModel


class StudentResponseDTO(BaseModel):
    id: int
    name: str
    age: int
    note: str
    teacher_id: int | None = None

    class Config:
        orm_mode = True
