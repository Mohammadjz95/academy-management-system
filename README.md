
# Academy Management System

A Python-based Academy Management System designed to manage the main operations of an educational academy.

## Features

### Student Management
- Add new students
- View all students
- Search students by name
- Update student information
- Delete students

### Teacher Management
- Register teachers
- View teacher information
- Store teaching specializations

### Course Management
- Create courses
- Assign teachers to courses
- Manage course information

### Enrollment Management
- Register students in courses
- View course enrollments

### Financial Management
- Record student payments
- Generate a basic financial report
- Calculate total income and payment count

### Attendance Management
- Record student attendance
- Track attendance status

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
git clone YOUR_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd academy_management
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the API

```bash
python main.py
```

Open the API documentation:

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

The application uses SQLite.

The database file is created automatically when the application initializes.

## Project Status

Initial development version. Features, integration and automated tests are subject to verification.

## Author

Mohammad Javaherzadeh
