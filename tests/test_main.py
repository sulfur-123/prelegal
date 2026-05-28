from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_hello() -> None:
    response = client.get("/hello")
    assert response.status_code == 200
    assert response.json() == "Hello World"


def test_status() -> None:
    response = client.get("/status")
    assert response.status_code == 200
    assert response.json() == "Service is running"


def test_version() -> None:
    response = client.get("/version")
    assert response.status_code == 200
    assert response.json() == "v1.0.0"


def test_docs_available() -> None:
    response = client.get("/docs")
    assert response.status_code == 200
