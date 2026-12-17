# LearnMate AI – Personalized Learning Assistant

A beginner-friendly AI/NLP capstone prototype aligned with UN Sustainable Development Goal 4: Quality Education.

## Features
- Student-friendly chatbot interface.
- TF-IDF vectorization and cosine similarity to match a question with the closest FAQ question.
- Topic-based learning resource recommendations.
- Study tips and a responsive dashboard.
- Runs locally; no paid API key is needed.

## Requirements
Python 3.9 or newer.

## Run the project
1. Open a terminal in this folder.
2. Create a virtual environment (optional but recommended):
   `python -m venv venv`
3. Activate it:
   - Windows: `venv\\Scripts\\activate`
   - macOS/Linux: `source venv/bin/activate`
4. Install packages: `pip install -r requirements.txt`
5. Start: `python app.py`
6. Open `http://127.0.0.1:5000` in your browser.

## How the NLP matching works
The application converts FAQ questions into TF-IDF vectors. When a student submits a question, it converts that text into a vector and calculates cosine similarity against the FAQ question vectors. The closest match is returned when its similarity score passes a small threshold. This is a lightweight text-matching prototype, not a large language model; answers are limited to the included FAQ knowledge base.

## Extend the project
Add more FAQ pairs in `FAQS` in `app.py`, expand `TOPIC_RESOURCES`, or connect a vetted educational API / larger language model in a future version.

## Repository
After testing, upload this folder to your own GitHub repository and paste the repository URL into your submission document. A GitHub URL is intentionally not fabricated here.
