from fastapi import FastAPI
from models import QuestionRequest
from database import init_db, save_question, get_last_question
import sqlite3
import requests

app = FastAPI(title="Quiz Service")

@app.post("/quiz")
def get_questions(request: QuestionRequest):
    conn = sqlite3.connect("quiz.db")
    init_db(conn)
    last_question = get_last_question(conn)
    
    added = 0
    attempts = 0
    max_retries = request.questions_num * 3

    while added < request.questions_num and attempts < max_retries:
        attempts += 1
        try:
            resp = requests.get(
                "https://opentdb.com/api.php",
                params={"amount": 1, "type": "multiple"},
                timeout=5
            )
            resp.raise_for_status()
            data = resp.json()
            if data["response_code"] != 0:
                continue
            item = data["results"][0]
            question = item["question"]
            answer = item["correct_answer"]
            q_id = abs(hash(question)) % (10**9)

            if save_question(conn, q_id, question, answer):
                added += 1

        except Exception:
            continue

    conn.close()
    return last_question or {}




# from fastapi import FastAPI
# from models import QuestionRequest
# from database import init_db, save_question, get_last_question
# import requests
# import time

# app = FastAPI(title="Quiz Service")
# init_db()

# @app.post("/quiz")
# def get_questions(request: QuestionRequest):
#     last_question = get_last_question()
#     added = 0
#     attempts = 0
#     max_retries = request.questions_num * 3

#     while added < request.questions_num and attempts < max_retries:
#         attempts += 1
#         try:
#             resp = requests.get(
#                 "https://opentdb.com/api.php",
#                 params={"amount": 1, "type": "multiple"},
#                 timeout=5
#             )
#             resp.raise_for_status()
#             data = resp.json()
#             if data["response_code"] != 0:
#                 continue
#             item = data["results"][0]
#             question = item["question"]
#             answer = item["correct_answer"]
#             q_id = abs(hash(question)) % (10**9)

#             if save_question(q_id, question, answer):
#                 added += 1

#         except Exception:
#             continue

#     return last_question or {}