Python Basics Quiz Game (PySide6)
📖 Overview

This is a simple Python Basics Quiz Game built using PySide6 (Qt for Python).
It provides a GUI-based multiple-choice quiz where users answer Python-related questions and receive a score at the end.

The application is designed as an interactive way to test fundamental Python knowledge while demonstrating GUI development with PySide6.

✨ Features

🎨 Modern GUI Design with styled labels, buttons, and background.

❓ Multiple-Choice Questions (radio buttons for answers).

➡️ Next Question Button to navigate through the quiz.

📊 Score Display at the end of the quiz.

🔄 Restart Quiz Button to replay without restarting the program.

🖥️ Responsive Layout using QVBoxLayout.

🛠️ Technologies Used

Python 3

PySide6 (Qt Widgets for GUI)

📂 Project Structure
quiz_game.py    # Main application file

🚀 How to Run
1. Install Requirements

Make sure you have Python installed (≥3.8).
Install PySide6 with pip:

pip install PySide6

2. Run the Application
python quiz_game.py

🖼️ Application Workflow

The application starts with a title and first question.

The user selects an answer using radio buttons.

Clicking Next Question checks the answer and loads the next one.

After finishing all questions, the final score is displayed.

A Restart Quiz button appears to replay the quiz.

📋 Example Questions

Which keyword is used to define a function in Python?

Which data type is mutable in Python?

What does PEP stand for in Python?

Which symbol is used for comments in Python?

What is the output of len([10, 20, 30])?

⚡ Code Highlights

Question & Answer Handling:
Defined as a list of dictionaries containing question, options, and answer.

State Tracking:

current_question → keeps track of which question is being displayed.

score → counts correct answers.

UI Components:

QLabel → for title, questions, and score.

QRadioButton + QButtonGroup → for multiple-choice answers.

QPushButton → for "Next Question" and "Restart Quiz".

📌 Future Improvements

Add a timer for each question.

Load questions from a JSON or database file instead of hardcoding.

Show correct/incorrect feedback after each answer.

Add more levels/difficulty.

👤 Author

Danish
Project created as part of practicing Python GUI development and quiz logic implementation.
