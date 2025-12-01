import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_quiz_endpoint():
    response = client.post("/quiz", json={"questions_num": 1})
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    if data:
        assert "question" in data
        assert "answer" in data

def test_quiz_invalid_input():
    response = client.post("/quiz", json={"questions_num": 0})
    assert response.status_code == 422