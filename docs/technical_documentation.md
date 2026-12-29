# Academy Management System

## Technical Documentation

### 1. Project Overview

Academy Management System is a Python-based application designed to manage the main operations of an educational academy.

The application provides a RESTful API and a basic desktop interface for managing student information and related academy records.

### 2. System Architecture

The project follows a modular structure that separates database operations, business logic, data validation, API endpoints, and desktop interface components.

Main modules:

- `database.py`: Database connection, table creation, and initialization.
- `models.py`: Data model definitions.
- `schemas.py`: Request data validation using Pydantic.
- `services.py`: Business logic and database operations.
- `api.py`: API routes and request handling.
- `main.py`: Application entry point and execution mode selection.
- `dashboard.py`: Tkinter-based desktop interface for student management.

### 3. Database Design

The application uses SQLite as its relational database.

The database contains the following tables:

| Table | Description |
|---|---|
| students | Stores student information. |
| teachers | Stores teacher information. |
| courses | Stores course information. |
| enrollments | Stores student course registration records. |
| payments | Stores payment records. |
| attendance | Stores student attendance records. |

Foreign key constraints are used to maintain relationships between related records.

The database is initialized automatically when the API application starts.

### 4. API Design

The RESTful API is developed using FastAPI.

**Base API Prefix:**

`/api/v1`

**Available Endpoints:**

| Method | Endpoint | Description |
|---|---|---|
| POST | /students | Create a student. |
| GET | /students | Retrieve the student list. |
| GET | /students/{id} | Retrieve a student by ID. |
| DELETE | /students/{id} | Delete a student. |
| POST | /teachers | Create a teacher. |
| GET | /teachers | Retrieve the teacher list. |
| POST | /courses | Create a course. |
| GET | /courses | Retrieve the course list. |
| POST | /enrollments | Create an enrollment record. |
| GET | /enrollments | Retrieve enrollment records. |
| POST | /payments | Record a payment. |
| GET | /reports/finance | Retrieve a financial report. |
| POST | /attendance | Record an attendance entry. |

Interactive API documentation is available through Swagger UI at:

`http://127.0.0.1:8000/docs`

### 5. Validation and Error Handling

Pydantic schemas are used to validate incoming request data before processing.

The API uses standard HTTP status codes:

- `200 OK`: Request completed successfully.
- `201 Created`: A resource was created successfully.
- `204 No Content`: A resource was deleted successfully.
- `404 Not Found`: Requested resource was not found.
- `409 Conflict`: A database conflict occurred.
- `422 Unprocessable Entity`: Request validation failed.

### 6. Desktop Application

The desktop interface is developed using Tkinter.

The current desktop application provides basic student management functionality, including adding, viewing, and deleting student records.

The desktop application can be started separately from the API.

### 7. Testing

Automated API tests are implemented using Pytest and FastAPI TestClient.

The test suite covers:

- API availability.
- Student creation and retrieval.
- Invalid input validation.
- Not-found responses.
- Teacher and course creation.
- Financial report responses.

Tests use an isolated temporary SQLite database to avoid modifying the application's main database during test execution.

### 8. Technologies

- Python
- FastAPI
- SQLite
- Pydantic
- Tkinter
- Pytest
- HTTPX

### 9. Running the Application

**Run the API:**

```bash
python main.py
```

**Run the desktop application:**

```bash
python main.py --mode desktop
```

**Run automated tests:**

```bash
pytest -v
```

### 10. Future Improvements

- Expand desktop management functionality for teachers and courses.
- Implement additional update and delete API endpoints.
- Add authentication and authorization.
- Expand reporting capabilities.
- Improve database transaction handling.
- Add more comprehensive automated tests.