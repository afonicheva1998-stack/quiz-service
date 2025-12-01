import pytest
import sqlite3
from database import init_db, save_question, get_last_question

def test_init_db(test_db):
    init_db(test_db)
    cursor = test_db.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='questions'")
    assert cursor.fetchone() is not None

def test_save_question(test_db):
    init_db(test_db)
    result = save_question(test_db, 123, "Какой цвет неба?", "Синий")
    assert result is True

    cursor = test_db.cursor()
    cursor.execute("SELECT question FROM questions WHERE id=?", (123,))
    row = cursor.fetchone()
    assert row is not None
    assert row[0] == "Какой цвет неба?"

def test_get_last_question(test_db):
    init_db(test_db)
    save_question(test_db, 1, "Вопрос 1", "Ответ 1")
    save_question(test_db, 2, "Вопрос 2", "Ответ 2")
    last = get_last_question(test_db)
    assert last is not None
    assert last["id"] == 2
    assert last["question"] == "Вопрос 2"