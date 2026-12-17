
// ==================== COMMON HELPERS ====================

async function api(url, options = {}) {
    const response = await fetch(url, {
        headers: { "Content-Type": "application/json" },
        ...options
    });

    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.error || "Something went wrong.");
    }

    return data;
}

function showMessage(element, message) {
    element.textContent = message;
}


// ==================== CHATBOT ====================

const form = document.getElementById("ask-form");
const input = document.getElementById("question");
const chat = document.getElementById("chat");

function addBubble(text, who, label) {
    const div = document.createElement("div");
    div.className = "bubble " + who;

    const b = document.createElement("b");
    b.textContent = label;

    const p = document.createElement("p");
    p.textContent = text;

    div.append(b, p);
    chat.appendChild(div);
    chat.scrollTop = chat.scrollHeight;
}

form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const q = input.value.trim();
    if (!q) return;

    addBubble(q, "user", "You");
    input.value = "";

    try {
        const d = await api("/ask", {
            method: "POST",
            body: JSON.stringify({ question: q })
        });

        addBubble(
            d.answer + " (Confidence: " +
            Math.round(d.confidence * 100) + "%)",
            "bot",
            "LearnMate · " + d.topic
        );

        loadDashboard();
    } catch (err) {
        addBubble(err.message, "bot", "LearnMate");
    }
});


// ==================== LEARNING RECOMMENDATIONS ====================

document.getElementById("recommend-btn").addEventListener("click", async () => {
    const topic = document.getElementById("topic").value;
    const list = document.getElementById("resource-list");

    try {
        const d = await api("/recommend", {
            method: "POST",
            body: JSON.stringify({ topic })
        });

        list.innerHTML = "";

        d.resources.forEach(item => {
            const row = document.createElement("div");
            row.className = "resource";
            row.textContent = "✧ " + item;
            list.appendChild(row);
        });
    } catch (err) {
        showMessage(list, err.message);
    }
});


// ==================== STUDENT DASHBOARD ====================

async function loadDashboard() {
    try {
        const d = await api("/api/dashboard");

        document.getElementById("stat-questions").textContent = d.questions_asked;
        document.getElementById("stat-quizzes").textContent = d.quizzes_completed;
        document.getElementById("stat-tasks").textContent =
            d.tasks_completed + " / " + d.total_tasks;
        document.getElementById("stat-topics").textContent = d.topics_explored;
        document.getElementById("stat-focus").textContent = d.focus_minutes;
    } catch (err) {
        console.error("Dashboard:", err);
    }
}


// ==================== QUIZ SYSTEM ====================

const quizArea = document.getElementById("quiz-area");
let currentQuiz = [];
let selectedAnswers = {};

document.getElementById("start-quiz").addEventListener("click", async () => {
    const topic = document.getElementById("quiz-topic").value;

    try {
        const d = await api(
            "/api/quiz?topic=" + encodeURIComponent(topic)
        );

        currentQuiz = d.questions;
        selectedAnswers = {};

        quizArea.innerHTML = "";

        currentQuiz.forEach((q, index) => {
            const card = document.createElement("div");
            card.className = "quiz-question";

            const heading = document.createElement("h3");
            heading.textContent = (index + 1) + ". " + q.question;
            card.appendChild(heading);

            q.options.forEach((option, optionIndex) => {
                const label = document.createElement("label");
                label.className = "quiz-option";

                const radio = document.createElement("input");
                radio.type = "radio";
                radio.name = "question-" + q.id;
                radio.value = optionIndex;

                radio.addEventListener("change", () => {
                    selectedAnswers[q.id] = optionIndex;
                });

                label.append(radio, document.createTextNode(option));
                card.appendChild(label);
            });

            quizArea.appendChild(card);
        });

        const submit = document.createElement("button");
        submit.textContent = "Submit Quiz";
        submit.addEventListener("click", submitQuiz);
        quizArea.appendChild(submit);

    } catch (err) {
        showMessage(quizArea, err.message);
    }
});

async function submitQuiz() {
    if (Object.keys(selectedAnswers).length !== currentQuiz.length) {
        alert("Please answer all questions before submitting.");
        return;
    }

    const topic = document.getElementById("quiz-topic").value;

    try {
        const d = await api("/api/quiz/submit", {
            method: "POST",
            body: JSON.stringify({
                topic,
                answers: selectedAnswers
            })
        });

        quizArea.innerHTML = "";

        const result = document.createElement("div");
        result.className = "quiz-result";

        const score = document.createElement("h3");
        score.textContent =
            "Your Score: " + d.score + " / " + d.total;

        const percentage = document.createElement("p");
        percentage.textContent = "Percentage: " + d.percentage + "%";

        const feedback = document.createElement("p");
        feedback.textContent =
            d.percentage >= 80 ? "Excellent work! Keep it up!" :
            d.percentage >= 50 ? "Good effort! Keep practising!" :
            "Keep learning. You can improve with practice!";

        result.append(score, percentage, feedback);
        quizArea.appendChild(result);

        d.results.forEach((item, index) => {
            const row = document.createElement("div");
            row.className = "answer-review";

            const title = document.createElement("b");
            title.textContent = (index + 1) + ". " + item.question;

            const status = document.createElement("p");
            status.textContent = item.correct ?
                "✓ Correct answer" : "✗ Incorrect answer";

            status.className = item.correct ? "correct" : "incorrect";

            const explanation = document.createElement("p");
            explanation.textContent = "Explanation: " + item.explanation;

            row.append(title, status, explanation);
            quizArea.appendChild(row);
        });

        loadDashboard();
        loadAnalytics();

    } catch (err) {
        alert(err.message);
    }
}


// ==================== STUDY PLANNER ====================

const taskForm = document.getElementById("task-form");
const taskList = document.getElementById("task-list");

async function loadTasks() {
    try {
        const tasks = await api("/api/tasks");
        taskList.innerHTML = "";

        if (tasks.length === 0) {
            taskList.textContent = "No study tasks yet. Add your first goal!";
            return;
        }

        tasks.forEach(task => {
            const row = document.createElement("div");
            row.className = "task-item";

            const label = document.createElement("label");

            const checkbox = document.createElement("input");
            checkbox.type = "checkbox";
            checkbox.checked = Boolean(task.completed);

            checkbox.addEventListener("change", async () => {
                try {
                    await api("/api/tasks/" + task.id, {
                        method: "PATCH",
                        body: JSON.stringify({
                            completed: checkbox.checked
                        })
                    });

                    loadTasks();
                    loadDashboard();
                } catch (err) {
                    alert(err.message);
                }
            });

            const details = document.createElement("span");
            details.textContent = task.subject + ": " + task.task;

            if (task.completed) {
                details.classList.add("completed-task");
            }

            label.append(checkbox, details);

            const del = document.createElement("button");
            del.textContent = "Delete";
            del.className = "delete-btn";

            del.addEventListener("click", async () => {
                if (!confirm("Delete this study task?")) return;

                try {
                    await api("/api/tasks/" + task.id, {
                        method: "DELETE"
                    });

                    loadTasks();
                    loadDashboard();
                } catch (err) {
                    alert(err.message);
                }
            });

            row.append(label, del);
            taskList.appendChild(row);
        });

    } catch (err) {
        showMessage(taskList, err.message);
    }
}

taskForm.addEventListener("submit", async (e) => {
    e.preventDefault();

    const subject = document.getElementById("task-subject").value.trim();
    const task = document.getElementById("task-name").value.trim();

    if (!subject || !task) return;

    try {
        await api("/api/tasks", {
            method: "POST",
            body: JSON.stringify({ subject, task })
        });

        taskForm.reset();
        loadTasks();
        loadDashboard();

    } catch (err) {
        alert(err.message);
    }
});


// ==================== DIGITAL FLASHCARDS ====================

let cards = [];
let cardIndex = 0;
let showingAnswer = false;

const flashcard = document.getElementById("flashcard");

async function loadFlashcards() {
    const topic = document.getElementById("flashcard-topic").value;

    try {
        const d = await api(
            "/api/flashcards?topic=" + encodeURIComponent(topic)
        );

        cards = d.flashcards;
        cardIndex = 0;
        showCard();

    } catch (err) {
        showMessage(flashcard, err.message);
    }
}

function showCard() {
    showingAnswer = false;

    if (!cards.length) return;

    flashcard.textContent = cards[cardIndex].question;

    document.getElementById("flip-card").textContent = "Show Answer";

    document.getElementById("card-count").textContent =
        "Card " + (cardIndex + 1) + " of " + cards.length;
}

document.getElementById("flashcard-topic")
    .addEventListener("change", loadFlashcards);

document.getElementById("flip-card").addEventListener("click", () => {
    if (!cards.length) return;

    showingAnswer = !showingAnswer;

    flashcard.textContent = showingAnswer ?
        cards[cardIndex].answer : cards[cardIndex].question;

    document.getElementById("flip-card").textContent =
        showingAnswer ? "Show Question" : "Show Answer";
});

document.getElementById("next-card").addEventListener("click", () => {
    if (!cards.length) return;

    cardIndex = (cardIndex + 1) % cards.length;
    showCard();
});


// ==================== POMODORO FOCUS TIMER ====================

let timerSeconds = 25 * 60;
let timerInterval = null;
let isBreak = false;

const timerDisplay = document.getElementById("timer-display");
const timerStatus = document.getElementById("timer-status");

function updateTimerDisplay() {
    const minutes = Math.floor(timerSeconds / 60);
    const seconds = timerSeconds % 60;

    timerDisplay.textContent =
        String(minutes).padStart(2, "0") + ":" +
        String(seconds).padStart(2, "0");
}

async function finishTimer() {
    clearInterval(timerInterval);
    timerInterval = null;

    if (!isBreak) {
        try {
            await api("/api/focus", {
                method: "POST",
                body: JSON.stringify({ minutes: 25 })
            });

            timerStatus.textContent =
                "Focus session completed! Time for a 5-minute break.";

            loadDashboard();
        } catch (err) {
            timerStatus.textContent = err.message;
        }

        isBreak = true;
        timerSeconds = 5 * 60;
    } else {
        timerStatus.textContent =
            "Break completed! Ready for another focus session.";

        isBreak = false;
        timerSeconds = 25 * 60;
    }

    updateTimerDisplay();
}

document.getElementById("start-timer").addEventListener("click", () => {
    if (timerInterval) return;

    timerStatus.textContent =
        isBreak ? "Enjoy your break!" : "Stay focused!";

    timerInterval = setInterval(() => {
        if (timerSeconds > 0) {
            timerSeconds--;
            updateTimerDisplay();
        } else {
            finishTimer();
        }
    }, 1000);
});

document.getElementById("pause-timer").addEventListener("click", () => {
    clearInterval(timerInterval);
    timerInterval = null;
    timerStatus.textContent = "Timer paused.";
});

document.getElementById("reset-timer").addEventListener("click", () => {
    clearInterval(timerInterval);
    timerInterval = null;
    isBreak = false;
    timerSeconds = 25 * 60;
    updateTimerDisplay();
    timerStatus.textContent = "Timer reset. Ready to focus!";
});


// ==================== LEARNING ANALYTICS ====================

async function loadAnalytics() {
    try {
        const d = await api("/api/analytics");

        const quizBox = document.getElementById("quiz-analytics");
        quizBox.innerHTML = "";

        if (!d.quiz_performance.length) {
            quizBox.textContent = "Complete a quiz to see your performance.";
        } else {
            d.quiz_performance.forEach(item => {
                const row = document.createElement("div");
                row.className = "analytics-row";

                const title = document.createElement("b");
                title.textContent = item.topic;

                const score = document.createElement("span");
                score.textContent =
                    item.average_score + "% average · " +
                    item.attempts + " attempts";

                const bar = document.createElement("div");
                bar.className = "progress-track";

                const fill = document.createElement("div");
                fill.className = "progress-fill";
                fill.style.width = item.average_score + "%";

                bar.appendChild(fill);
                row.append(title, score, bar);
                quizBox.appendChild(row);
            });
        }

        const recent = document.getElementById("recent-results");
        recent.innerHTML = "";

        if (!d.recent_quizzes.length) {
            recent.textContent = "No quiz results yet.";
        } else {
            d.recent_quizzes.forEach(item => {
                const row = document.createElement("div");
                row.className = "analytics-row";

                const date = new Date(item.created_at + " UTC");

                row.textContent =
                    item.topic + " · " + item.score + "/" +
                    item.total + " · " + date.toLocaleDateString();

                recent.appendChild(row);
            });
        }

        const activity = document.getElementById("activity-analytics");
        activity.innerHTML = "";

        if (!d.daily_activity.length) {
            activity.textContent = "No learning activity yet.";
        } else {
            d.daily_activity.forEach(item => {
                const row = document.createElement("div");
                row.className = "analytics-row";

                const date = document.createElement("span");
                date.textContent = item.day;

                const count = document.createElement("b");
                count.textContent = item.questions + " questions";

                row.append(date, count);
                activity.appendChild(row);
            });
        }

    } catch (err) {
        console.error("Analytics:", err);
    }
}

document.getElementById("refresh-analytics")
    .addEventListener("click", loadAnalytics);


// ==================== INITIAL LOAD ====================

loadDashboard();
loadTasks();
loadFlashcards();
loadAnalytics();
updateTimerDisplay();
