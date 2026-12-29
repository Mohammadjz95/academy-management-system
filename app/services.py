# import sqlite3
from app.database import get_connection


def to_dict(data):
    if hasattr(data, "model_dump"):
        return data.model_dump()
    return dict(data)


# ---------------- STUDENTS ----------------

def create_student(data):
    data = to_dict(data)

    with get_connection() as db:
        cursor = db.execute(
            """
            INSERT INTO students (name, age, phone)
            VALUES (?, ?, ?)
            """,
            (data["name"], data["age"], data.get("phone"))
        )
        student_id = cursor.lastrowid

    return get_student(student_id)


def get_student(student_id):
    with get_connection() as db:
        student = db.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()

    return dict(student) if student else None


def list_students(search=None):
    with get_connection() as db:
        if search:
            students = db.execute(
                """
                SELECT * FROM students
                WHERE name LIKE ?
                ORDER BY id
                """,
                (f"%{search}%",)
            ).fetchall()
        else:
            students = db.execute(
                "SELECT * FROM students ORDER BY id"
            ).fetchall()

    return [dict(student) for student in students]


def update_student(student_id, data):
    data = to_dict(data)

    allowed_fields = {"name", "age", "phone"}
    updates = {
        key: value
        for key, value in data.items()
        if key in allowed_fields
    }

    if not updates:
        return get_student(student_id)

    fields = ", ".join(f"{key} = ?" for key in updates)
    values = list(updates.values()) + [student_id]

    with get_connection() as db:
        cursor = db.execute(
            f"UPDATE students SET {fields} WHERE id = ?",
            values
        )

        if cursor.rowcount == 0:
            return None

    return get_student(student_id)


def delete_student(student_id):
    with get_connection() as db:
        cursor = db.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )

        return cursor.rowcount > 0


# ---------------- TEACHERS ----------------

def create_teacher(data):
    data = to_dict(data)

    with get_connection() as db:
        cursor = db.execute(
            """
            INSERT INTO teachers (name, phone, specialization)
            VALUES (?, ?, ?)
            """,
            (
                data["name"],
                data.get("phone"),
                data.get("specialization")
            )
        )

        teacher_id = cursor.lastrowid
        teacher = db.execute(
            "SELECT * FROM teachers WHERE id = ?",
            (teacher_id,)
        ).fetchone()

    return dict(teacher)


def list_teachers():
    with get_connection() as db:
        teachers = db.execute(
            "SELECT * FROM teachers ORDER BY id"
        ).fetchall()

    return [dict(teacher) for teacher in teachers]


# ---------------- COURSES ----------------

def create_course(data):
    data = to_dict(data)

    with get_connection() as db:
        cursor = db.execute(
            """
            INSERT INTO courses
            (title, description, price, teacher_id)
            VALUES (?, ?, ?, ?)
            """,
            (
                data["title"],
                data.get("description"),
                data["price"],
                data.get("teacher_id")
            )
        )

        course_id = cursor.lastrowid
        course = db.execute(
            "SELECT * FROM courses WHERE id = ?",
            (course_id,)
        ).fetchone()

    return dict(course)


def list_courses():
    with get_connection() as db:
        courses = db.execute(
            "SELECT * FROM courses ORDER BY id"
        ).fetchall()

    return [dict(course) for course in courses]


# ---------------- ENROLLMENTS ----------------

def create_enrollment(data):
    data = to_dict(data)

    with get_connection() as db:
        cursor = db.execute(
            """
            INSERT INTO enrollments (student_id, course_id)
            VALUES (?, ?)
            """,
            (data["student_id"], data["course_id"])
        )

        enrollment_id = cursor.lastrowid
        enrollment = db.execute(
            "SELECT * FROM enrollments WHERE id = ?",
            (enrollment_id,)
        ).fetchone()

    return dict(enrollment)


def list_enrollments():
    with get_connection() as db:
        enrollments = db.execute(
            "SELECT * FROM enrollments ORDER BY id"
        ).fetchall()

    return [dict(item) for item in enrollments]


# ---------------- PAYMENTS ----------------

def create_payment(data):
    data = to_dict(data)

    with get_connection() as db:
        cursor = db.execute(
            """
            INSERT INTO payments
            (student_id, course_id, amount, description)
            VALUES (?, ?, ?, ?)
            """,
            (
                data["student_id"],
                data["course_id"],
                data["amount"],
                data.get("description")
            )
        )

        payment_id = cursor.lastrowid
        payment = db.execute(
            "SELECT * FROM payments WHERE id = ?",
            (payment_id,)
        ).fetchone()

    return dict(payment)


def get_financial_report():
    with get_connection() as db:
        total = db.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM payments"
        ).fetchone()[0]

        count = db.execute(
            "SELECT COUNT(*) FROM payments"
        ).fetchone()[0]

    return {
        "total_income": total,
        "payment_count": count
    }


# ---------------- ATTENDANCE ----------------

def create_attendance(data):
    data = to_dict(data)

    with get_connection() as db:
        cursor = db.execute(
            """
            INSERT INTO attendance
            (student_id, course_id, session_date, status)
            VALUES (?, ?, ?, ?)
            """,
            (
                data["student_id"],
                data["course_id"],
                str(data["session_date"]),
                data["status"]
            )
        )

        attendance_id = cursor.lastrowid
        attendance = db.execute(
            "SELECT * FROM attendance WHERE id = ?",
            (attendance_id,)
        ).fetchone()

    return dict(attendance)
