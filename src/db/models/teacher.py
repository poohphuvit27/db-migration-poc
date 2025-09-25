from sqlalchemy import Column, Integer, String
from src.db.models.base import Base


class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(Integer, primary_key=True)
    name = Column(String(60), unique=True)
    subject = Column(String(100))

    class Config:
        orm_mode = True

    def __repr__(self):
        return f"id: {self.id}, name: {self.name}, subject: {self.subject}"
