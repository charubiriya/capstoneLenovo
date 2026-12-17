
from flask import Flask, render_template, request, jsonify
import re
import math
import sqlite3
from pathlib import Path
from collections import Counter
from datetime import datetime

app = Flask(__name__)

# Database is stored in the project folder
DB_PATH = Path(__file__).with_name("learnmate.db")


# -------------------- DATABASE --------------------

def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS chat_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question TEXT NOT NULL,
                topic TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS quiz_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                score INTEGER NOT NULL,
                total INTEGER NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS study_tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject TEXT NOT NULL,
                task TEXT NOT NULL,
                completed INTEGER DEFAULT 0,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        db.execute("""
            CREATE TABLE IF NOT EXISTS focus_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                minutes INTEGER NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)


# -------------------- CHATBOT DATA --------------------

FAQS = [
    ("What is artificial intelligence?",
     "Artificial Intelligence (AI) is the ability of computers to perform tasks that usually require human intelligence."),

    ("What is machine learning?",
     "Machine Learning is a branch of AI where computers learn patterns from data."),

    ("What is natural language processing?",
     "NLP helps computers understand and respond to human language."),

    ("What is Python?",
     "Python is a popular programming language used in web development, automation and AI."),

    ("What is a database?",
     "A database is an organized collection of information that can be stored and managed electronically."),

    ("Explain photosynthesis.",
     "Photosynthesis is the process by which green plants use sunlight, water and carbon dioxide to produce food and oxygen."),

    ("What is climate change?",
     "Climate change refers to long-term changes in temperature and weather patterns."),

    ("How can I improve my study habits?",
     "Study in focused sessions, take short breaks, practise active recall and revise regularly."),

    ("What is the difference between AI and machine learning?",
     "AI is the broader field of intelligent machines. Machine Learning is one approach within AI."),

    ("What is the water cycle?",
     "The water cycle includes evaporation, condensation, precipitation and collection.")
]

TOPIC_RESOURCES = {
    "AI & Technology": [
        "Introduction to Artificial Intelligence",
        "Machine Learning Basics",
        "Natural Language Processing"
    ],
    "Programming": [
        "Python Fundamentals",
        "Problem Solving with Algorithms",
        "Introduction to Databases"
    ],
    "Science": [
        "Photosynthesis and Plant Life",
        "The Water Cycle",
        "Climate and Environment"
    ],
    "Study Skills": [
        "Active Recall Practice",
        "Pomodoro Study Planning",
        "Revision and Note-making"
    ]
}


# -------------------- QUIZ QUESTIONS --------------------

QUIZZES = {
    "AI & Technology": [
        {
            "id": 1,
            "question": "What does AI stand for?",
            "options": ["Automatic Internet", "Artificial Intelligence",
                        "Advanced Information", "Applied Integration"],
            "answer": 1,
            "explanation": "AI stands for Artificial Intelligence."
        },
        {
            "id": 2,
            "question": "Which field helps computers understand human language?",
            "options": ["NLP", "Networking", "Database", "Graphics"],
            "answer": 0,
            "explanation": "Natural Language Processing helps computers understand language."
        },
        {
            "id": 3,
            "question": "Machine Learning is a branch of which field?",
            "options": ["Biology", "AI", "Chemistry", "Geography"],
            "answer": 1,
            "explanation": "Machine Learning is a branch of Artificial Intelligence."
        }
    ],
    "Programming": [
        {
            "id": 4,
            "question": "Which language is popular for AI development?",
            "options": ["HTML", "CSS", "Python", "SQL"],
            "answer": 2,
            "explanation": "Python is widely used in AI and machine learning."
        },
        {
            "id": 5,
            "question": "Which keyword defines a function in Python?",
            "options": ["function", "def", "func", "method"],
            "answer": 1,
            "explanation": "The def keyword is used to define a Python function."
        },
        {
            "id": 6,
            "question": "What is a database?",
            "options": ["A collection of organized data",
                        "A programming language", "An operating system",
                        "A web browser"],
            "answer": 0,
            "explanation": "A database stores and organizes information."
        }
    ],
    "Science": [
        {
            "id": 7,
            "question": "Which gas do plants absorb during photosynthesis?",
            "options": ["Oxygen", "Nitrogen", "Carbon dioxide", "Hydrogen"],
            "answer": 2,
            "explanation": "Plants absorb carbon dioxide during photosynthesis."
        },
        {
            "id": 8,
            "question": "What is the main source of energy for Earth?",
            "options": ["Moon", "Sun", "Wind", "Soil"],
            "answer": 1,
            "explanation": "The Sun is Earth's primary energy source."
        },
        {
            "id": 9,
            "question": "Which process changes water into water vapour?",
            "options": ["Freezing", "Condensation", "Evaporation", "Collection"],
            "answer": 2,
            "explanation": "Evaporation changes liquid water into water vapour."
        }
    ],
    "Study Skills": [
        {
            "id": 10,
            "question": "What is active recall?",
            "options": ["Rereading without thinking",
                        "Remembering information without looking",
                        "Copying notes", "Skipping revision"],
            "answer": 1,
            "explanation": "Active recall means retrieving information from memory."
        },
        {
            "id": 11,
            "question": "What is the purpose of a study timetable?",
            "options": ["To avoid studying", "To organize study time",
                        "To increase distractions", "To skip breaks"],
            "answer": 1,
            "explanation": "A timetable helps organize subjects and study sessions."
        },
        {
            "id": 12,
            "question": "What is a useful revision technique?",
            "options": ["Spaced repetition", "Never reviewing",
                        "Multitasking", "Skipping difficult topics"],
            "answer": 0,
            "explanation": "Spaced repetition reviews information at planned intervals."
        }
    ]
}


# -------------------- FLASHCARDS --------------------

FLASHCARDS = {
    "AI & Technology": [
        {"question": "What is Artificial Intelligence?",
         "answer": "Technology that enables machines to perform tasks requiring human-like intelligence."},
        {"question": "What is Machine Learning?",
         "answer": "A branch of AI where computers learn patterns from data."},
        {"question": "What is NLP?",
         "answer": "Natural Language Processing helps computers understand human language."}
    ],
    "Programming": [
        {"question": "What is Python?",
         "answer": "A high-level programming language used for many applications."},
        {"question": "What is a variable?",
         "answer": "A named storage location used to hold a value."},
        {"question": "What is a database?",
         "answer": "An organized collection of data."}
    ],
    "Science": [
        {"question": "What is photosynthesis?",
         "answer": "The process plants use to make food using sunlight."},
        {"question": "What is evaporation?",
         "answer": "The change of liquid water into water vapour."},
        {"question": "What is climate change?",
         "answer": "Long-term changes in Earth's temperatures and weather patterns."}
    ],
    "Study Skills": [
        {"question": "What is active recall?",
         "answer": "Testing yourself by remembering information without looking at notes."},
        {"question": "What is the Pomodoro technique?",
         "answer": "A time-management method using focused work sessions and short breaks."},
        {"question": "What is spaced repetition?",
         "answer": "Reviewing information at increasing time intervals."}
    ]
}


# -------------------- NLP FUNCTIONS --------------------

def tokenize(text):
    return re.findall(r'\b[a-z]+\b', text.lower())


def similarity(text1, text2):
    words1 = Counter(tokenize(text1))
    words2 = Counter(tokenize(text2))

    common = set(words1) | set(words2)
    dot = sum(words1[w] * words2[w] for w in common)

    length1 = math.sqrt(sum(v * v for v in words1.values()))
    length2 = math.sqrt(sum(v * v for v in words2.values()))

    if length1 == 0 or length2 == 0:
        return 0

    return dot / (length1 * length2)


def find_answer(question):
    best_score = 0
    best_answer = None

    for faq_question, answer in FAQS:
        score = similarity(question, faq_question)

        if score > best_score:
            best_score = score
            best_answer = answer

    if best_score < 0.15:
        return (
            "Sorry, I don't have an answer yet. "
            "Try asking about AI, Python, databases, science or study skills.",
            "General",
            best_score
        )

    q = question.lower()

    if any(w in q for w in ["ai", "artificial", "machine", "nlp", "language"]):
        topic = "AI & Technology"
    elif any(w in q for w in ["python", "database", "program"]):
        topic = "Programming"
    elif any(w in q for w in ["plant", "water", "climate", "photosynthesis"]):
        topic = "Science"
    else:
        topic = "Study Skills"

    return best_answer, topic, best_score


# -------------------- MAIN PAGE --------------------

@app.route("/")
def home():
    return render_template("index.html")


# -------------------- CHATBOT --------------------

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json(silent=True) or {}
    question = (data.get("question") or "").strip()

    if not question:
        return jsonify({
            "answer": "Please type a question first.",
            "topic": "General",
            "confidence": 0
        }), 400

    answer, topic, confidence = find_answer(question)

    with get_db() as db:
        db.execute(
            "INSERT INTO chat_history (question, topic) VALUES (?, ?)",
            (question, topic)
        )

    return jsonify({
        "answer": answer,
        "topic": topic,
        "confidence": round(confidence, 2),
        "suggestions": TOPIC_RESOURCES.get(topic, [])
    })


# -------------------- RECOMMENDATIONS --------------------

@app.route("/recommend", methods=["POST"])
def recommend():
    data = request.get_json(silent=True) or {}
    topic = data.get("topic", "AI & Technology")

    return jsonify({
        "topic": topic,
        "resources": TOPIC_RESOURCES.get(
            topic, TOPIC_RESOURCES["AI & Technology"]
        )
    })


# -------------------- STUDENT DASHBOARD --------------------

@app.route("/api/dashboard")
def dashboard():
    with get_db() as db:
        questions = db.execute(
            "SELECT COUNT(*) FROM chat_history"
        ).fetchone()[0]

        quizzes = db.execute(
            "SELECT COUNT(*) FROM quiz_results"
        ).fetchone()[0]

        tasks = db.execute(
            "SELECT COUNT(*) FROM study_tasks WHERE completed = 1"
        ).fetchone()[0]

        total_tasks = db.execute(
            "SELECT COUNT(*) FROM study_tasks"
        ).fetchone()[0]

        focus_minutes = db.execute(
            "SELECT COALESCE(SUM(minutes), 0) FROM focus_sessions"
        ).fetchone()[0]

        topics = db.execute(
            "SELECT COUNT(DISTINCT topic) FROM chat_history"
        ).fetchone()[0]

    return jsonify({
        "questions_asked": questions,
        "quizzes_completed": quizzes,
        "tasks_completed": tasks,
        "total_tasks": total_tasks,
        "topics_explored": topics,
        "focus_minutes": focus_minutes
    })


# -------------------- QUIZ SYSTEM --------------------

@app.route("/api/quiz")
def get_quiz():
    topic = request.args.get("topic", "AI & Technology")

    if topic not in QUIZZES:
        return jsonify({"error": "Invalid quiz topic."}), 400

    questions = []

    for item in QUIZZES[topic]:
        questions.append({
            "id": item["id"],
            "question": item["question"],
            "options": item["options"]
        })

    return jsonify({"topic": topic, "questions": questions})


@app.route("/api/quiz/submit", methods=["POST"])
def submit_quiz():
    data = request.get_json(silent=True) or {}
    topic = data.get("topic")
    answers = data.get("answers", {})

    if topic not in QUIZZES or not isinstance(answers, dict):
        return jsonify({"error": "Invalid quiz submission."}), 400

    questions = QUIZZES[topic]
    score = 0
    results = []

    for item in questions:
        selected = answers.get(str(item["id"]))
        correct = selected is not None and str(selected) == str(item["answer"])

        if correct:
            score += 1

        results.append({
            "question": item["question"],
            "selected": selected,
            "correct_answer": item["answer"],
            "correct": correct,
            "explanation": item["explanation"]
        })

    with get_db() as db:
        db.execute(
            "INSERT INTO quiz_results (topic, score, total) VALUES (?, ?, ?)",
            (topic, score, len(questions))
        )

    return jsonify({
        "score": score,
        "total": len(questions),
        "percentage": round(score / len(questions) * 100),
        "results": results
    })


# -------------------- STUDY PLANNER --------------------

@app.route("/api/tasks", methods=["GET", "POST"])
def tasks():
    if request.method == "GET":
        with get_db() as db:
            rows = db.execute(
                "SELECT * FROM study_tasks ORDER BY id DESC"
            ).fetchall()

        return jsonify([dict(row) for row in rows])

    data = request.get_json(silent=True) or {}
    subject = (data.get("subject") or "").strip()
    task = (data.get("task") or "").strip()

    if not subject or not task:
        return jsonify({"error": "Subject and task are required."}), 400

    with get_db() as db:
        cursor = db.execute(
            "INSERT INTO study_tasks (subject, task) VALUES (?, ?)",
            (subject, task)
        )
        task_id = cursor.lastrowid

    return jsonify({
        "message": "Study task added successfully.",
        "id": task_id
    }), 201


@app.route("/api/tasks/<int:task_id>", methods=["PATCH", "DELETE"])
def update_task(task_id):
    with get_db() as db:
        existing = db.execute(
            "SELECT * FROM study_tasks WHERE id = ?", (task_id,)
        ).fetchone()

        if existing is None:
            return jsonify({"error": "Task not found."}), 404

        if request.method == "DELETE":
            db.execute("DELETE FROM study_tasks WHERE id = ?", (task_id,))
            return jsonify({"message": "Task deleted."})

        data = request.get_json(silent=True) or {}
        completed = data.get("completed")

        if not isinstance(completed, bool):
            return jsonify({"error": "Completed must be true or false."}), 400

        db.execute(
            "UPDATE study_tasks SET completed = ? WHERE id = ?",
            (int(completed), task_id)
        )

    return jsonify({"message": "Task updated successfully."})


# -------------------- FLASHCARDS --------------------

@app.route("/api/flashcards")
def get_flashcards():
    topic = request.args.get("topic", "AI & Technology")

    if topic not in FLASHCARDS:
        return jsonify({"error": "Invalid flashcard topic."}), 400

    return jsonify({
        "topic": topic,
        "flashcards": FLASHCARDS[topic]
    })


# -------------------- FOCUS TIMER --------------------

@app.route("/api/focus", methods=["POST"])
def save_focus_session():
    data = request.get_json(silent=True) or {}
    minutes = data.get("minutes", 25)

    if not isinstance(minutes, int) or minutes < 1 or minutes > 180:
        return jsonify({"error": "Enter a valid focus duration."}), 400

    with get_db() as db:
        db.execute(
            "INSERT INTO focus_sessions (minutes) VALUES (?)",
            (minutes,)
        )

    return jsonify({
        "message": "Focus session saved.",
        "minutes": minutes
    })


# -------------------- LEARNING ANALYTICS --------------------

@app.route("/api/analytics")
def analytics():
    with get_db() as db:
        quiz_rows = db.execute("""
            SELECT topic, AVG(score * 100.0 / total) AS average_score,
                   COUNT(*) AS attempts
            FROM quiz_results
            GROUP BY topic
        """).fetchall()

        activity_rows = db.execute("""
            SELECT DATE(created_at) AS day, COUNT(*) AS questions
            FROM chat_history
            GROUP BY DATE(created_at)
            ORDER BY day DESC
            LIMIT 7
        """).fetchall()

        recent_results = db.execute("""
            SELECT topic, score, total, created_at
            FROM quiz_results
            ORDER BY id DESC
            LIMIT 5
        """).fetchall()

    return jsonify({
        "quiz_performance": [
            {
                "topic": row["topic"],
                "average_score": round(row["average_score"], 1),
                "attempts": row["attempts"]
            }
            for row in quiz_rows
        ],
        "daily_activity": [
            dict(row) for row in reversed(activity_rows)
        ],
        "recent_quizzes": [
            dict(row) for row in recent_results
        ]
    })


# -------------------- START APPLICATION --------------------

init_db()

if __name__ == "__main__":
    app.run(debug=True)
