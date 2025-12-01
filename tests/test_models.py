import pytest
from models import QuestionRequest

def test_question_request_valid():
    req = QuestionRequest(questions_num=5)
    assert req.questions_num == 5

def test_question_request_invalid():
    with pytest.raises(ValueError):
        QuestionRequest(questions_num=0)
    with pytest.raises(ValueError):
        QuestionRequest(questions_num=101)