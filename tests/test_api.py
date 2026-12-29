import pytest

from fastapi.testclient import TestClient

from main import app
from app import database


@pytest.fixture
def client(tmp_path, monkeypatch):
    test_db = tmp_path / "test_academy.db"
    monkeypatch.setattr(database, "DB_PATH", test_db)

    with TestClient(app) as test_client:
        yield test_client


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_create_student(client):
    response = client.post(
        "/api/v1/students",
        json={
            "name": "Ali Ahmadi",
            "age": 20,
            "phone": "09120000001"
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Ali Ahmadi"
    assert response.json()["age"] == 20


def test_list_students(client):
    response = client.get("/api/v1/students")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_student_not_found(client):
    response = client.get("/api/v1/students/999999")

    assert response.status_code == 404


def test_create_student_invalid_data(client):
    response = client.post(
        "/api/v1/students",
        json={
            "name": "Al",
            "age": 5
        }
    )

    assert response.status_code == 422


def test_create_teacher(client):
    response = client.post(
        "/api/v1/teachers",
        json={
            "name": "Reza Ahmadi",
            "phone": "09120000002",
            "specialization": "Python"
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Reza Ahmadi"


def test_create_course(client):
    response = client.post(
        "/api/v1/courses",
        json={
            "title": "Python Programming",
            "description": "Python fundamentals",
            "price": 1500000
        }
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Python Programming"


def test_financial_report(client):
    response = client.get("/api/v1/reports/finance")

    assert response.status_code == 200
    assert "total_income" in response.json()
    assert "payment_count" in response.json()
