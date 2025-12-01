import sqlite3
from fastapi.testclient import TestClient
from main import app

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture
def test_db():
    conn = sqlite3.connect('test_quiz.db')  # отдельная БД для тестов
    conn.execute("""
        CREATE TABLE IF NOT EXISTS questions (
            id INTEGER PRIMARY KEY,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            created_at TEXT NOT NULL,
            UNIQUE(question)
        )
    """)
    conn.commit()
    yield conn
    conn.close()
