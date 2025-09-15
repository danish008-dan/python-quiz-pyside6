# ==============================
# Python Basics Quiz Game (PySide6)
# Author: Danish
# ==============================

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QVBoxLayout, QPushButton, QRadioButton, QButtonGroup
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont, QColor, QPalette


class QuizApp(QWidget):
    def __init__(self):
        super().__init__()  # Initialize parent QWidget

        # ---- Window setup ----
        self.setWindowTitle("Python Basics Quiz")
        self.setGeometry(200, 200, 600, 400)

        # ---- Background color ----
        palette = self.palette()
        palette.setColor(QPalette.Window, QColor("#f5f5f5"))
        self.setPalette(palette)

        # ---- Quiz data ----
        self.questions = [
            {
                "question": "Which keyword is used to define a function in Python?",
                "options": ["func", "define", "def", "function"],
                "answer": "def",
            },
            {
                "question": "Which data type is mutable in Python?",
                "options": ["tuple", "list", "string", "int"],
                "answer": "list",
            },
            {
                "question": "What does PEP stand for in Python?",
                "options": [
                    "Python Enhancement Proposal",
                    "Programming Easy Protocol",
                    "Python Effective Process",
                    "Performance Enhancement Plan",
                ],
                "answer": "Python Enhancement Proposal",
            },
            {
                "question": "Which symbol is used for comments in Python?",
                "options": ["//", "/* */", "#", "<!-- -->"],
                "answer": "#",
            },
            {
                "question": "What is the output of: len([10, 20, 30])?",
                "options": ["3", "10", "30", "Error"],
                "answer": "3",
            },
        ]

        # ---- Trackers ----
        self.current_question = 0
        self.score = 0

        # ---- Title Label ----
        self.title_label = QLabel("Python Basics Quiz")
        self.title_label.setFont(QFont("Arial", 20, QFont.Bold))
        self.title_label.setAlignment(Qt.AlignCenter)
        self.title_label.setStyleSheet("color: #2c3e50; margin-bottom: 20px;")

        # ---- Question Label ----
        self.question_label = QLabel("")
        self.question_label.setFont(QFont("Arial", 14))
        self.question_label.setWordWrap(True)
        self.question_label.setStyleSheet("color: #34495e; margin: 10px;")

        # ---- Option buttons ----
        self.option_group = QButtonGroup()
        self.option_buttons = []
        for i in range(4):
            btn = QRadioButton()
            btn.setFont(QFont("Arial", 12))
            btn.setStyleSheet("color: #2c3e50; margin: 5px;")
            self.option_group.addButton(btn)
            self.option_buttons.append(btn)

        # ---- Next Question Button ----
        self.next_button = QPushButton("Next Question")
        self.next_button.setFont(QFont("Arial", 12, QFont.Bold))
        self.next_button.setStyleSheet(
            "background-color: #27ae60; color: white; padding: 8px; border-radius: 8px;"
        )
        self.next_button.clicked.connect(self.next_question)

        # ---- Score Label ----
        self.score_label = QLabel("")
        self.score_label.setFont(QFont("Arial", 14, QFont.Bold))
        self.score_label.setAlignment(Qt.AlignCenter)
        self.score_label.setStyleSheet("color: #8e44ad; margin-top: 15px;")

        # ---- Refresh Button (hidden at start) ----
        self.refresh_button = QPushButton("Restart Quiz")
        self.refresh_button.setFont(QFont("Arial", 12, QFont.Bold))
        self.refresh_button.setStyleSheet(
            "background-color: #2980b9; color: white; padding: 8px; border-radius: 8px;"
        )
        self.refresh_button.clicked.connect(self.restart_quiz)  # Restart on click
        self.refresh_button.hide()  # Hide until quiz ends

        # ---- Layout ----
        layout = QVBoxLayout()
        layout.addWidget(self.title_label)
        layout.addWidget(self.question_label)
        for btn in self.option_buttons:
            layout.addWidget(btn)
        layout.addWidget(self.next_button)
        layout.addWidget(self.score_label)
        layout.addWidget(self.refresh_button)  # Add restart button to layout
        self.setLayout(layout)

        # ---- Load first question ----
        self.load_question()

    def load_question(self):
        """Load the current question and its options"""
        if self.current_question < len(self.questions):
            q = self.questions[self.current_question]
            self.question_label.setText(f"Q{self.current_question+1}. {q['question']}")
            for i, option in enumerate(q["options"]):
                self.option_buttons[i].setText(option)
                self.option_buttons[i].setChecked(False)
        else:
            self.show_result()

    def next_question(self):
        """Check selected answer and load next question"""
        selected_btn = self.option_group.checkedButton()
        if selected_btn:
            answer = selected_btn.text()
            correct = self.questions[self.current_question]["answer"]
            if answer == correct:
                self.score += 1

        self.current_question += 1
        self.load_question()

    def show_result(self):
        """Display final score and show restart button"""
        for btn in self.option_buttons:
            btn.hide()
        self.question_label.hide()
        self.next_button.hide()
        self.score_label.setText(
            f"Quiz Completed!\nYour Score: {self.score}/{len(self.questions)}"
        )
        self.refresh_button.show()  # Show refresh button at the end

    def restart_quiz(self):
        """Reset quiz to start again"""
        self.current_question = 0  # Reset to first question
        self.score = 0             # Reset score
        self.score_label.setText("")  # Clear score label

        # Show UI elements again
        for btn in self.option_buttons:
            btn.show()
        self.question_label.show()
        self.next_button.show()
        self.refresh_button.hide()

        # Load first question again
        self.load_question()


# ---- Main app runner ----
if __name__ == "__main__":
    app = QApplication(sys.argv)
    quiz = QuizApp()
    quiz.show()
    sys.exit(app.exec())
