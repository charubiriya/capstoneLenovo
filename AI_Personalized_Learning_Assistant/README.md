
# LearnMate AI – Personalized Learning Assistant

An AI-powered personalized learning platform designed to make education more interactive, accessible, and engaging.

## About the Project

LearnMate AI helps students learn concepts, explore educational resources, practice quizzes, organize study goals, and track their learning progress through a single platform.

The project supports **SDG 4: Quality Education** by promoting accessible and personalized learning.

## Features

### 1. AI Chatbot
- Answers student questions.
- Provides educational explanations.
- Uses similarity-based matching to find relevant answers.

### 2. Topic Recommendations
- Recommends learning resources.
- Organizes resources by subject and topic.

### 3. Student Dashboard
- Tracks questions asked.
- Displays quiz attempts.
- Tracks completed study tasks.
- Shows topics explored and focus sessions.

### 4. Interactive Quiz System
- Topic-wise multiple-choice questions.
- Instant feedback.
- Displays scores and correct answers.

### 5. Personalized Study Planner
- Add study tasks and goals.
- Mark tasks as completed.
- Delete tasks when no longer needed.

### 6. Digital Flashcards
- Revise important concepts.
- Flip cards to reveal answers.
- Navigate between flashcards.

### 7. Focus Timer
- 25-minute focus sessions.
- 5-minute break sessions.
- Tracks completed focus sessions.

### 8. Learning Analytics
- Displays quiz performance.
- Shows recent quiz results.
- Tracks daily learning activity.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- SQLite
- Git and GitHub

## Project Structure

```text
AI_Personalized_Learning_Assistant/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── app.js
│
└── screenshots/
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/charubiriya/capstoneLenovo.git
```

2. Open the project folder:

```bash
cd capstoneLenovo/AI_Personalized_Learning_Assistant
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python app.py
```

5. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Database

The application uses SQLite to store:
- Chat history
- Quiz results
- Study planner tasks
- Focus session records

The database is created automatically when the application starts.

## Purpose

The goal of LearnMate AI is to provide students with a simple, interactive, and personalized learning environment that supports independent learning and better study habits.

## Future Scope

- User registration and login
- More quiz questions and subjects
- Advanced AI-powered recommendations
- Personalized learning paths
- Cloud database integration

## Author

Developed as an AI Capstone Project.
