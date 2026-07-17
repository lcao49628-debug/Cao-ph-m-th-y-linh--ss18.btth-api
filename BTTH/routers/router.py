from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import handle_connect_DB
from schemas import student_schema, enrollment_schema
from service import student_service

router = APIRouter(tags=["Student - Enrollment"])


@router.get("/students/{student_id}", response_model=student_schema.StudentDetailResponse)
def get_student_detail(student_id: int, db: Session = Depends(handle_connect_DB)):

    result = student_service.handle_get_student_detail_service(student_id=student_id, db=db)

    if result == student_service.NOT_FOUND_STUDENT:
        raise HTTPException(
            status_code=404,
            detail="Sinh viên không tồn tại"
        )

    return result


@router.post("/enrollments", status_code=status.HTTP_201_CREATED)
def create_enrollment(payload: enrollment_schema.EnrollmentCreate, db: Session = Depends(handle_connect_DB)):

    result = student_service.handle_create_enrollment_service(payload=payload, db=db)

    if result == student_service.NOT_FOUND_STUDENT:
        raise HTTPException(
            status_code=404,
            detail="Sinh viên không tồn tại"
        )

    if result == student_service.NOT_FOUND_COURSE:
        raise HTTPException(
            status_code=404,
            detail="Khóa học không tồn tại"
        )

    if result == student_service.STUDENT_INACTIVE:
        raise HTTPException(
            status_code=400,
            detail="Sinh viên không hoạt động"
        )

    if result == student_service.COURSE_CLOSED:
        raise HTTPException(
            status_code=400,
            detail="Khóa học đã đóng"
        )

    if result == student_service.ENROLLMENT_EXIST:
        raise HTTPException(
            status_code=400,
            detail="Sinh viên đã đăng ký khóa học"
        )

    return result