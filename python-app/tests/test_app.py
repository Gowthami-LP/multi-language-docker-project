"""Tests for the FastAPI application."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home():
    """Test the application home endpoint."""
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["application"] == "Python FastAPI"
    assert response.json()["status"] == "running"


def test_health():
    """Test the application health endpoint."""
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
