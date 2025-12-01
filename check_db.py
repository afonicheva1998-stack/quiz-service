import sqlite3

conn = sqlite3.connect('quiz.db')
cursor = conn.cursor()

# Проверяем, есть ли таблица и данные
cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='questions'")
table_exists = cursor.fetchone()

if table_exists:
    print("Таблица 'questions' существует")
    cursor.execute("SELECT COUNT(*) FROM questions")
    count = cursor.fetchone()[0]
    print(f"Количество сохраненных вопросов: {count}")
    
    if count > 0:
        print("\nСодержимое базы данных:")
        cursor.execute("SELECT * FROM questions LIMIT 5")
        rows = cursor.fetchall()
        for row in rows:
            print(f"ID: {row[0]}")
            print(f"Вопрос: {row[1]}")
            print(f"Ответ: {row[2]}")
            print(f"Дата: {row[3]}")
            print("-" * 50)
else:
    print("Таблица 'questions' не существует")

conn.close()