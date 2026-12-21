# Chatbot (Python + Flask + AI)

A chatbot with a web chat page. It answers from its own topics, uses an AI model for general questions, and can answer questions from an uploaded PDF.

## Features

- Web chat page (HTML, CSS, JavaScript)
- Flask backend with chat and PDF upload
- Own topics in intents.json, matched with scikit-learn
- General answers from the Gemini API
- Upload a PDF and ask questions about it

## How to Run

1. Create and activate a virtual environment: `python -m venv venv`, then `venv\Scripts\activate`
2. Install packages: `pip install -r requirements.txt`
3. Create a file named `.env` containing: `GEMINI_API_KEY=your-key-here`
4. Start the server: `python app.py`
5. Open http://127.0.0.1:5000 in your browser

## Future Improvements

- Separate PDF storage for each visitor
- Handle larger PDFs
- Deploy as a live website