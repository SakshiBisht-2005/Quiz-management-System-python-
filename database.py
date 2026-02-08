import sqlite3
import random

def save_questions(questions, class_level, subject):
    conn = sqlite3.connect("quiz.db")
    cur = conn.cursor()

    cur.execute("DROP TABLE IF EXISTS quiz")
    cur.execute("""
    CREATE TABLE quiz (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        class TEXT,
        subject TEXT,
        question TEXT,
        option1 TEXT,
        option2 TEXT,
        option3 TEXT,
        option4 TEXT,
        answer TEXT
    )
    """)

    for q in questions:
        options = q["incorrect_answers"] + [q["correct_answer"]]
        random.shuffle(options)

        cur.execute("""
        INSERT INTO quiz VALUES (NULL,?,?,?,?,?,?,?,?)
        """, (
            class_level,
            subject,
            q["question"],
            options[0],
            options[1],
            options[2],
            options[3],
            q["correct_answer"]
        ))

    conn.commit()
    conn.close()
