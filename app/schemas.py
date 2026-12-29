
from pydantic import BaseModel, Field
from typing import Optional
from datetime import date


class StudentCreate(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    age: int = Field(ge=7, le=90)
    phone: Optional[str] = None


class TeacherCreate(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    phone: Optional[str] = None
    specialization: Optional[str] = None


class CourseCreate(BaseModel):
    title: str = Field(min_length=3, max_length=150)
    description: Optional[str] = None
    price: float = Field(ge=0)
    teacher_id: Optional[int] = Field(default=None, gt=0)


class EnrollmentCreate(BaseModel):
    student_id: int = Field(gt=0)
    course_id: int = Field(gt=0)


class PaymentCreate(BaseModel):
    student_id: int = Field(gt=0)
    course_id: int = Field(gt=0)
    amount: float = Field(gt=0)
    description: Optional[str] = None


class AttendanceCreate(BaseModel):
    student_id: int = Field(gt=0)
    course_id: int = Field(gt=0)
    session_date: date
    status: str = Field(pattern="^(present|absent)$")
