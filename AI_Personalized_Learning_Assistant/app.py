
from flask import Flask, render_template, request, jsonify
import re
import math
from collections import Counter

app = Flask(__name__)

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

def tokenize(text):
    return re.findall(r'\b[a-z]+\b', text.lower())

def similarity(text1, text2):
    words1 = Counter(tokenize(text1))
    words2 = Counter(tokenize(text2))

    common = set(words1) | set(words2)

    dot = sum(words1[w] * words2[w] for w in common)

    length1 = math.sqrt(sum(v*v for v in words1.values()))
    length2 = math.sqrt(sum(v*v for v in words2.values()))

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

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json(silent=True) or {}
    question = (data.get("question") or "").strip()

    if not question:
        return jsonify({
            "answer": "Please type a question first.",
            "topic": "General",
            "confidence": 0
        })

    answer, topic, confidence = find_answer(question)

    return jsonify({
        "answer": answer,
        "topic": topic,
        "confidence": round(confidence, 2),
        "suggestions": TOPIC_RESOURCES.get(topic, [])
    })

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

if __name__ == "__main__":
    app.run(debug=True)
