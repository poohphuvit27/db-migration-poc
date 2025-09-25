from pydantic import BaseModel, Field


class TeacherCreateDTO(BaseModel):
    name: str = Field(..., max_length=60, example="John Smith")
    subject: str = Field(..., max_length=60, example="John Smith")
