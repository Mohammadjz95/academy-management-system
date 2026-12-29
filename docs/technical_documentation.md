
# Academy Management System
## Technical Documentation

### 1. Project Overview

Academy Management System is a Python application designed to manage educational academy operations.

The project provides a REST API and a desktop interface for managing students and related academy information.

### 2. Architecture

The application is organized into separate modules:

- `database.py`: Database connection and initialization.
- `models.py`: Core data models.
- `schemas.py`: Data validation using Pydantic.
- `services.py`: Business logic and database operations.
- `api.py`: REST API endpoints.
- `main.py`: Application entry point.
- `dashboard.py`: Desktop graphical interface.

### 3. Database Design

The application uses SQLite with the following tables:

| Table | Description |
|---|---|
| students | Student information |
| teachers | Teacher information |
| courses | Course information |
| enrollments | Student course registrations |
| payments | Payment records |
| attendance | Attendance records |

Foreign keys are used to define relationships between related records.

### 4. API Design

The API is developed using FastAPI.

Base URL:

`/api/v1`

Available endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /students | Create student |
| GET | /students | List students |
| GET | /students/{id} | Retrieve student |
| DELETE | /students/{id} | Delete student |
| POST | /teachers | Create teacher |
| GET | /teachers | List teachers |
| POST | /courses | Create course |
| GET | /courses | List courses |
| POST | /enrollments | Create enrollment |
| GET | /enrollments | List enrollments |
| POST | /payments | Record payment |
| GET | /reports/finance | Financial report |
| POST | /attendance | Record attendance |

### 5. Validation and Error Handling

Pydantic schemas validate incoming request data.

The API uses HTTP status codes to communicate results:

- 200: Successful request
- 201: Resource created
- 204: Resource deleted
- 404: Resource not found
- 409: Database conflict
- 422: Validation error

### 6. Testing

Automated API tests are written using Pytest and FastAPI TestClient.

Test coverage includes basic API operations, validation and error responses.

### 7. Technologies

- Python
- FastAPI
- SQLite
- Pydantic
- Tkinter
- Pytest
- HTTPX

### 8. Future Improvements

- Complete desktop management modules.
- Improve database transaction handling.
- Add independent test database configuration.
- Add authentication and authorization.
- Expand reporting capabilities.
- Improve validation and error handling.
