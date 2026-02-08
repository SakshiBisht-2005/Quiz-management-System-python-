import sqlite3
import random
from ui import title, success, error

def play_quiz():
    conn = sqlite3.connect("quiz.db")
    cur = conn.cursor()

    title("QUIZ START")

    username = input("Enter your name: ")
    class_level = input("Enter class (6-12): ")
    subject = input("Enter subject: ")

    cur.execute("""
    SELECT question, option1, option2, option3, option4, answer
    FROM quiz WHERE class=? AND subject=?
    """, (class_level, subject))

    questions = cur.fetchall()

    if not questions:
        error("No questions found!")
        return

    random.shuffle(questions)

    score = 0

    for i, q in enumerate(questions, 1):
        print(f"\nQ{i}. {q[0]}")
        for idx in range(1, 5):
            print(f"{idx}. {q[idx]}")

        try:
            ans = int(input("Choose (1-4): "))
            if ans not in range(1, 5):
                raise ValueError

            if q[ans] == q[5]:
                score += 1
                success("Correct!")
            else:
                error(f"Wrong! Answer: {q[5]}")
        except:
            error("Invalid input")

    print("\nFinal Score:", score, "/", len(questions))
    conn.close()
