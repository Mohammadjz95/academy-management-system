# Academy Management System

A Python-based Academy Management System designed to manage the main operations of an educational academy.

## Features

- **Student Management:** Create, view, retrieve, and delete student records.
- **Teacher Management:** Create and list teacher records.
- **Course Management:** Create and list courses.
- **Enrollment Management:** Register students in courses and view enrollment records.
- **Payment Management:** Record student payments.
- **Financial Reporting:** Generate a basic financial report.
- **Attendance Management:** Record student attendance.
- **Desktop Application:** Basic graphical interface for student management.
- **RESTful API:** Structured API endpoints for academy operations.
- **API Documentation:** Interactive documentation powered by Swagger UI.
- **Database:** SQLite database with relational tables and foreign key constraints.
- **Input Validation:** Data validation using Pydantic.
- **Automated Testing:** API tests using Pytest and FastAPI TestClient.

## Technologies

- Python
- FastAPI
- SQLite
- Pydantic
- Tkinter
- Pytest
- HTTPX

## Project Structure

```text
academy_management/
│
├── app/
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── services.py
│   └── api.py
│
├── desktop/
│   └── dashboard.py
│
├── tests/
│   └── test_api.py
│
├── docs/
│   └── technical_documentation.md
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Mohammadjz95/academy-management-system.git
```

Navigate to the project directory:

```bash
cd academy-management-system
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the API

```bash
python main.py
```

## Open the API Documentation

After starting the API, open the following address in your browser:

```text
http://127.0.0.1:8000/docs
```

## Run the Desktop Application

```bash
python main.py --mode desktop
```

## Run Tests

```bash
pytest -v
```

## Database

The application uses SQLite as its database.

The database file is created automatically when the application initializes.

## Project Status

The project is currently in its initial development stage.

Core features have been implemented, including student, teacher, course, enrollment, payment, and attendance management through the API.

A basic desktop interface is available for student management.

Automated API tests are included using Pytest and FastAPI TestClient.

Further improvements and additional features are planned.

## Author

Mohammad Javaherzadeh