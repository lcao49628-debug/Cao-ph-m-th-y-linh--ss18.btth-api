from pydantic import BaseModel, ConfigDict
from schemas.department import DepartmentResponse
from schemas.course_schema import CourseResponse

class StudentCreate(BaseModel):
    full_name: str
    status: str
    department_id: int


class StudentResponse(BaseModel):
    id: int
    full_name: str
    status: str
    department_id: int

    model_config = ConfigDict(from_attributes=True)


class StudentDetailResponse(BaseModel):
    id: int
    full_name: str
    status: str
    department: DepartmentResponse
    courses: list[CourseResponse]

    model_config = ConfigDict(from_attributes=True)