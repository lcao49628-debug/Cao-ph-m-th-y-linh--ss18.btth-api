from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

class CourseModel(Base):
    __tablename__ = "course"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    status = Column(String(20), nullable=False)

    students = relationship("StudentModel", secondary="enrollment", back_populates="courses")