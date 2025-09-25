from sqlalchemy import Column, DateTime, String, Integer, ForeignKey, func
from sqlalchemy.orm import relationship
from src.db.models.base import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String(60), unique=True)
    age = Column(Integer)
    note = Column(String(200))
    create_at = Column(DateTime, default=func.now())

    teacher_id = Column(Integer, ForeignKey("teachers.id"))
    teacher = relationship("Teacher", backref="students")

    class Config:
        orm_mode = True

    def __repr__(self):
        return f"id: {self.id}, name: {self.name}, teacher_id: {self.teacher_id}"
