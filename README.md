# 🎯 Quiz Management System

A **console-based Quiz Management System** developed using **Python** that allows users to import quiz questions from an online API, store them in a local SQLite database, and conduct interactive multiple-choice quizzes with automatic scoring.

---

## 🚀 Project Features

* Fetches quiz questions dynamically from an online API
* Class-based difficulty level selection (6–12)
* Stores questions locally using SQLite database
* Interactive multiple-choice quiz system
* Automatic score calculation and result evaluation
* Colorful and user-friendly command-line interface
* Modular and well-structured code

---

## 🛠 Technologies Used

* **Programming Language:** Python
* **Database:** SQLite
* **API:** Open Trivia Database (OpenTDB)
* **Libraries:**

  * `requests` – for API calls
  * `sqlite3` – for database operations
  * `colorama` – for colorful CLI interface

---

## 📂 Project Structure & File Explanation

```
Quiz-Management-System/
│
├── main.py
├── quiz_api.py
├── database.py
├── quiz_play.py
├── ui.py
├── README.md
```

### 🔹 `main.py`

* Entry point of the application
* Displays the main menu
* Allows users to:

  * Import questions from API
  * Start the quiz
  * Exit the application
* Coordinates interaction between all other modules

---

### 🔹 `quiz_api.py`

* Handles communication with the online quiz API
* Fetches quiz questions based on class level
* Maps class level to difficulty (easy / medium / hard)
* Returns formatted question data to the main program

---

### 🔹 `database.py`

* Manages SQLite database operations
* Creates the quiz table
* Stores imported questions in the database
* Handles insertion and persistence of quiz data

---

### 🔹 `quiz_play.py`

* Contains the core quiz logic
* Retrieves questions from the database
* Displays questions and multiple-choice options
* Validates user input
* Calculates score and displays final result

---

### 🔹 `ui.py`

* Responsible for improving user interface
* Uses Colorama for colored and styled output
* Displays titles, success messages, and error messages
* Makes the CLI more attractive and readable

---

## ▶ How to Run the Project

### Step 1: Install Required Libraries

```bash
pip install requests colorama
```

### Step 2: Run the Application

```bash
python main.py
```

---

## 🧪 How the Project Works

1. User selects **Import Questions** from the menu
2. Questions are fetched from the API and saved in SQLite
3. User starts the quiz
4. Questions are displayed one by one with options
5. User selects answers
6. Final score and performance feedback are shown

---

## 🎓 Academic Use

* Suitable for **BCA / BSc IT / Computer Science** students
* Can be submitted as:

  * Mini Project
  * Practical Assignment
  * Python Project

---

## 👩‍💻 Author

**Sakshi**
BCA Student

---

## 📌 Future Enhancements (Optional)

* Add leaderboard system
* Store quiz results history
* GUI using Tkinter
* Web version using Flask or Django

---

⭐ If you find this project useful, feel free to star the repository!
