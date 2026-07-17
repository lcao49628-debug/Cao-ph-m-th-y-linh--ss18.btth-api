from database import Base
from sqlalchemy import Column, Integer, ForeignKey

class EnrollmentModel(Base):
    __tablename__ = "enrollment"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("student.id"))
    course_id = Column(Integer, ForeignKey("course.id"))