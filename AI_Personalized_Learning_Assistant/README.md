# LearnMate AI – Personalized Learning Assistant 🎓

**A Lenovo Leap NextGen Scholar Capstone Project**

An AI-powered learning assistant designed to make education more accessible, interactive and personalized.

**Domain:** Artificial Intelligence & Natural Language Processing  
**Technology:** Python, Flask, HTML, CSS, JavaScript  
**SDG Alignment:** United Nations Sustainable Development Goal 4 – Quality Education

---

## 📌 Project Overview

LearnMate AI is a web-based Personalized Learning Assistant that helps students access learning support through an interactive chatbot.

The application uses Natural Language Processing (NLP) techniques to understand student questions and identify the most relevant answers from a predefined knowledge base. It also provides topic-based learning resources and study tips.

The goal is to create a simple, accessible and student-friendly learning experience.

## 🎯 Problem Statement

Students often face difficulties finding relevant learning resources, getting quick answers to academic questions and following a structured learning approach.

LearnMate AI aims to address these challenges through an interactive platform that provides accessible learning assistance and personalized educational support.

## 🎯 Project Objectives

- Make learning support easily accessible to students.
- Provide relevant answers to student queries.
- Recommend topic-based learning resources.
- Encourage independent and self-paced learning.
- Demonstrate practical applications of AI and NLP in education.

## ✨ Key Features

- **Interactive AI Chatbot:** Allows students to ask questions through a simple interface.
- **NLP-Based Question Matching:** Uses TF-IDF vectorization and cosine similarity to identify relevant FAQ answers.
- **Learning Resource Recommendations:** Suggests resources based on selected topics.
- **Study Tips:** Provides useful guidance to support effective learning.
- **Responsive Interface:** Offers a student-friendly dashboard.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| NLP | Text processing and question matching |
| HTML | Web page structure |
| CSS | Styling and layout |
| JavaScript | Frontend interactions |

## 🧠 How the AI/NLP Matching Works

1. The application stores predefined questions and answers in an FAQ knowledge base.
2. TF-IDF converts the questions into numerical vectors.
3. The student's question is compared with existing FAQ questions.
4. Cosine similarity measures how closely the questions match.
5. The application returns the closest relevant answer when the similarity score meets the configured threshold.

*Note: This project uses lightweight NLP-based text matching rather than a large language model.*

## 📂 Project Structure

```text
AI_Personalized_Learning_Assistant/
│
├── app.py
├── requirements.txt
├── README.md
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

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.9 or newer
- Visual Studio Code (recommended)
- Git (optional)

### Steps to Run

**1. Clone the repository**

```bash
git clone https://github.com/charubiriya/capstoneLenovo.git
```

**2. Navigate to the project folder**

```bash
cd capstoneLenovo/AI_Personalized_Learning_Assistant
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
python app.py
```

**5. Open in your browser**

```text
http://127.0.0.1:5000
```

## 📸 Application Screenshots

Screenshots of the working application will be added here.

<!-- Add screenshots here after uploading them to the GitHub repository. -->

## 🌍 Sustainable Development Goal 4 – Quality Education

LearnMate AI aligns with **UN SDG 4: Quality Education**, which focuses on ensuring inclusive and equitable quality education and promoting lifelong learning opportunities for all.

The project explores how AI-based learning support can help students access educational information and develop independent learning habits.

## 🚀 Future Enhancements

- Expand the FAQ knowledge base.
- Support multiple languages.
- Add student progress tracking.
- Integrate more educational resources.
- Explore advanced AI models for improved question understanding.

## 👩‍💻 Project Information

**Project Name:** LearnMate AI – Personalized Learning Assistant  
**Program:** Lenovo Leap NextGen Scholar  
**Project Type:** AI Capstone Project  
**SDG:** Goal 4 – Quality Education

---

*Developed as part of the Lenovo Leap NextGen Scholar Capstone Project.*
