from quiz_api import get_question
from database import save_questions
from quiz_play import play_quiz
from ui import title, success, error, menu

while True:
    title("QUIZ MANAGEMENT SYSTEM")
    menu("1. Import Questions from API")
    menu("2. Start Quiz")
    menu("3. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        cls = input("Class (6-12): ")
        subject = input("Subject: ")

        questions = get_question(cls, subject)
        if questions:
            save_questions(questions, cls, subject)
            success("Questions imported successfully")
        else:
            error("API failed or no questions found")

    elif choice == "2":
        play_quiz()

    elif choice == "3":
        success("Thank you for using Quiz App 👋")
        break

    else:
        error("Invalid choice")
