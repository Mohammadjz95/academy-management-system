import sqlite3

from fastapi import APIRouter, HTTPException, status

from app import services
from app.schemas import (
    StudentCreate,
    TeacherCreate,
    CourseCreate,
    EnrollmentCreate,
    PaymentCreate,
    AttendanceCreate,
)


router = APIRouter()


def handle_database_error(error):
    raise HTTPException(
        status_code=status.HTTP_409_CONFLICT,
        detail="This operation conflicts with existing database data."
    ) from error


# ---------------- STUDENTS ----------------

@router.post("/students", status_code=status.HTTP_201_CREATED)
def create_student(data: StudentCreate):
    try:
        return services.create_student(data)
    except sqlite3.IntegrityError as error:
        handle_database_error(error)


@router.get("/students")
def list_students(search: str | None = None):
    return services.list_students(search)


@router.get("/students/{student_id}")
def get_student(student_id: int):
    student = services.get_student(student_id)

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


@router.delete("/students/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int):
    try:
        deleted = services.delete_student(student_id)
    except sqlite3.IntegrityError as error:
        handle_database_error(error)

    if not deleted:
        raise HTTPException(status_code=404, detail="Student not found")


# ---------------- TEACHERS ----------------

@router.post("/teachers", status_code=status.HTTP_201_CREATED)
def create_teacher(data: TeacherCreate):
    try:
        return services.create_teacher(data)
    except sqlite3.IntegrityError as error:
        handle_database_error(error)


@router.get("/teachers")
def list_teachers():
    return services.list_teachers()


# ---------------- COURSES ----------------

@router.post("/courses", status_code=status.HTTP_201_CREATED)
def create_course(data: CourseCreate):
    try:
        return services.create_course(data)
    except sqlite3.IntegrityError as error:
        handle_database_error(error)


@router.get("/courses")
def list_courses():
    return services.list_courses()


# ---------------- ENROLLMENTS ----------------

@router.post("/enrollments", status_code=status.HTTP_201_CREATED)
def create_enrollment(data: EnrollmentCreate):
    try:
        return services.create_enrollment(data)
    except sqlite3.IntegrityError as error:
        handle_database_error(error)


@router.get("/enrollments")
def list_enrollments():
    return services.list_enrollments()


# ---------------- PAYMENTS ----------------

@router.post("/payments", status_code=status.HTTP_201_CREATED)
def create_payment(data: PaymentCreate):
    try:
        return services.create_payment(data)
    except sqlite3.IntegrityError as error:
        handle_database_error(error)


@router.get("/reports/finance")
def financial_report():
    return services.get_financial_report()


# ---------------- ATTENDANCE ----------------

@router.post("/attendance", status_code=status.HTTP_201_CREATED)
def create_attendance(data: AttendanceCreate):
    try:
        return services.create_attendance(data)
    except sqlite3.IntegrityError as error:
        handle_database_error(error)
