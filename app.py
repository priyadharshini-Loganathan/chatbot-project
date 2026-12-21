from flask import Flask, jsonify, render_template, request
from pypdf import PdfReader

from chatbot import get_response

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024  # max upload: 10 MB

# Stores the text of the last uploaded PDF
pdf_text = ""


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload():
    global pdf_text

    file = request.files.get("pdf")
    if file is None or not file.filename.lower().endswith(".pdf"):
        return jsonify({"message": "Please choose a PDF file."}), 400

    try:
        reader = PdfReader(file.stream)
        text = ""
        for page in reader.pages:
            text += (page.extract_text() or "") + "\n"
    except Exception:
        return jsonify({"message": "Sorry, I could not read that PDF."}), 400

    if not text.strip():
        return jsonify(
            {"message": "This PDF has no readable text. It may be a scanned PDF."}
        ), 400

    pdf_text = text
    return jsonify(
        {"message": "PDF uploaded: " + file.filename + ". Ask me questions about it!"}
    )


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    message = data.get("message", "")
    reply = get_response(message, pdf_text)
    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True)