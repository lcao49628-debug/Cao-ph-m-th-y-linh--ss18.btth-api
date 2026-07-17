from sqlalchemy.orm import Session, joinedload
from models import StudentModel, CourseModel, EnrollmentModel
from schemas import enrollment_schema

NOT_FOUND_STUDENT = "NOT_FOUND_STUDENT"
NOT_FOUND_COURSE = "NOT_FOUND_COURSE"
STUDENT_INACTIVE = "STUDENT_INACTIVE"
COURSE_CLOSED = "COURSE_CLOSED"
ENROLLMENT_EXIST = "ENROLLMENT_EXIST"


def handle_get_student_detail_service(student_id: int, db: Session):
    find_student_db = db.query(StudentModel).filter(StudentModel.id == student_id).first()
    if not find_student_db:
        return NOT_FOUND_STUDENT

    return find_student_db


def handle_create_enrollment_service(payload: enrollment_schema.EnrollmentCreate, db: Session):

    find_student_db = db.query(StudentModel).filter(StudentModel.id == payload.student_id).first()

    if not find_student_db:
        return NOT_FOUND_STUDENT

    if find_student_db.status != "ACTIVE":
        return STUDENT_INACTIVE

    find_course_db = db.query(CourseModel).filter(CourseModel.id == payload.course_id).first()

    if not find_course_db:
        return NOT_FOUND_COURSE

    if find_course_db.status != "OPEN":
        return COURSE_CLOSED

    find_enrollment_db = db.query(EnrollmentModel).filter(
        EnrollmentModel.student_id == payload.student_id,
        EnrollmentModel.course_id == payload.course_id).first()

    if find_enrollment_db:
        return ENROLLMENT_EXIST

    new_enrollment_db = EnrollmentModel(student_id=payload.student_id, course_id=payload.course_id)

    db.add(new_enrollment_db)
    db.commit()
    db.refresh(new_enrollment_db)

    return new_enrollment_db