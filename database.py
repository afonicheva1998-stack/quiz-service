import sqlite3
import datetime

def init_db(conn):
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

def save_question(conn, q_id, question, answer):
    try:
        conn.execute(
            "INSERT INTO questions (id, question, answer, created_at) VALUES (?, ?, ?, ?)",
            (q_id, question, answer, datetime.datetime.now(datetime.UTC).isoformat())
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False

def get_last_question(conn):
    cur = conn.cursor()
    cur.execute("SELECT id, question, answer, created_at FROM questions ORDER BY rowid DESC LIMIT 1")
    row = cur.fetchone()
    if row:
        return {"id": row[0], "question": row[1], "answer": row[2], "created_at": row[3]}
    return None





# import sqlite3
# from typing import Optional
# import datetime

# DB_PATH = "quiz.db"

# def init_db():
#     with sqlite3.connect(DB_PATH) as conn:
#         conn.execute("""
#             CREATE TABLE IF NOT EXISTS questions (
#                 id INTEGER PRIMARY KEY,
#                 question TEXT NOT NULL,
#                 answer TEXT NOT NULL,
#                 created_at TEXT NOT NULL,
#                 UNIQUE(question)
#             )
#         """)
#         conn.commit()

# def save_question(q_id: int, question: str, answer: str) -> bool:
#     try:
#         with sqlite3.connect(DB_PATH) as conn:
#             conn.execute(
#                 "INSERT INTO questions (id, question, answer, created_at) VALUES (?, ?, ?, ?)",
#                 (q_id, question, answer, datetime.datetime.utcnow().isoformat())
#             )
#             conn.commit()
#         return True
#     except sqlite3.IntegrityError:
#         return False

# def get_last_question() -> Optional[dict]:
#     with sqlite3.connect(DB_PATH) as conn:
#         cur = conn.cursor()
#         cur.execute(
#             "SELECT id, question, answer, created_at FROM questions ORDER BY rowid DESC LIMIT 1"
#         )
#         row = cur.fetchone()
#         if row:
#             return {
#                 "id": row[0],
#                 "question": row[1],
#                 "answer": row[2],
#                 "created_at": row[3]
#             }
#     return None

