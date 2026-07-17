from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

class DepartmentModel(Base):
    __tablename__ = "department"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)

    students = relationship("StudentModel", back_populates="department")