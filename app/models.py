from dataclasses import dataclass
from typing import Optional


@dataclass
class Student:
    id: Optional[int]
    name: str
    age: int
    phone: Optional[str] = None


@dataclass
class Teacher:
    id: Optional[int]
    name: str
    phone: Optional[str] = None
    specialization: Optional[str] = None


@dataclass
class Course:
    id: Optional[int]
    title: str
    description: Optional[str] = None
    price: float = 0
    teacher_id: Optional[int] = None
