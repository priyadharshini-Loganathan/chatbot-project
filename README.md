# Chatbot (Python + Flask + AI)

A chatbot with a web chat page. It answers from its own topics, uses an AI model for general questions, and can answer questions from an uploaded PDF.

**Live demo:** https://chatbot-project-ppb7.onrender.com

> The demo runs on a free server that sleeps when nobody is using it. The first visit can take up to a minute to load. After that it is fast.

## Features

- Web chat page (HTML, CSS, JavaScript)
- Flask backend with chat and PDF upload
- Own topics in intents.json, matched with scikit-learn
- General answers from the Gemini API
- Upload a PDF and ask questions about it
- Each visitor's PDF is kept separate from other visitors

## How to Run on Your Own Computer

1. Create and activate a virtual environment: `python -m venv venv`, then `venv\Scripts\activate`
2. Install packages: `pip install -r requirements.txt`
3. Create a file named `.env` containing: `GEMINI_API_KEY=your-key-here`
4. Start the server: `python app.py`
5. Open http://127.0.0.1:5000 in your browser (this address works only on your own computer, while the app is running)

## Deployment

Deployed on Render as a Python web service.

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`
- The Gemini key is stored as an environment variable on Render, not in the code.

## Future Improvements

- Handle larger PDFs
- Save PDFs so they are not lost when the server restarts
- Add limits so one visitor cannot use up the AI quota
