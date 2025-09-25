from pydantic import BaseModel, Field
from typing import Optional


class StudentUpdateDTO(BaseModel):
    name: Optional[str] = Field(None, max_length=60)
    age: Optional[int] = Field(None, ge=0)
    note: Optional[str] = Field(None, max_length=200)
    teacher_id: Optional[int] = None
