import json
import os
import random

from dotenv import load_dotenv
from google import genai
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Read the secret key from the .env file
load_dotenv()

# If you ever get a "model not found" error, change this name
MODEL_NAME = "gemini-3.5-flash-lite"

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Read the intents file
with open("intents.json", encoding="utf-8") as f:
    data = json.load(f)

# Make the two lists
patterns = []
tags = []

for intent in data["intents"]:
    for pattern in intent["patterns"]:
        patterns.append(pattern)
        tags.append(intent["tag"])

# Turn all example sentences into numbers
vectorizer = TfidfVectorizer()
pattern_numbers = vectorizer.fit_transform(patterns)


def ask_ai(message, document_text=""):
    """Send the message to Gemini. If a PDF was uploaded, include its text."""
    if document_text:
        prompt = (
            "You are a helpful assistant. Answer the question using only the "
            "document below. If the answer is not in the document, say so.\n\n"
            "DOCUMENT:\n" + document_text[:30000] + "\n\n"
            "QUESTION: " + message
        )
    else:
        prompt = (
            "You are a friendly chatbot. Answer clearly in a few sentences.\n\n"
            "User: " + message
        )

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
        )
        print("AI text:", response.text)
        if not response.text:
            print("AI full response:", response)
            return "Sorry, the AI sent an empty answer. Please try again."
        return response.text
    except Exception as e:
        print("AI error:", e)
        return "Sorry, the AI could not answer right now."


def get_response(message, document_text=""):
    # If a PDF is loaded, always answer from the PDF
    if document_text:
        return ask_ai(message, document_text)

    # Turn the user's message into numbers
    message_numbers = vectorizer.transform([message.lower()])

    # Score the message against every example sentence
    scores = cosine_similarity(message_numbers, pattern_numbers)[0]
    best = scores.argmax()

    # If the bot is not very sure, ask the AI
    if scores[best] < 0.8:
        return ask_ai(message)

    # Otherwise find the topic and pick one of its replies
    best_tag = tags[best]
    for intent in data["intents"]:
        if intent["tag"] == best_tag:
            return random.choice(intent["responses"])


# Chat in the terminal only when this file is run directly
if __name__ == "__main__":
    while True:
        text = input("You: ")
        if text == "quit":
            break
        print("Bot:", get_response(text))