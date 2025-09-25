from pydantic import BaseModel, Field


class StudentCreateDTO(BaseModel):
    name: str = Field(..., max_length=60, example="John Smith")
    age: int = Field(..., ge=0, example=20)
    note: str = Field("", max_length=200, example="Enrolled in science stream")
    teacher_id: int = Field(None, example=1)
