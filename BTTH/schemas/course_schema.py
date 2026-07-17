from pydantic import BaseModel, ConfigDict

class CourseCreate(BaseModel):
    name: str
    status: str


class CourseResponse(BaseModel):
    id: int
    name: str
    status: str

    model_config = ConfigDict(from_attributes=True)