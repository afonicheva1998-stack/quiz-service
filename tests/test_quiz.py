import os
import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_questions_empty():
   
    if os.path.exists("quiz.db"):
        os.remove("quiz.db")
    
    response = client.post("/quiz", json={"questions_num": 1})
    assert response.status_code == 200
    assert response.json() == {}