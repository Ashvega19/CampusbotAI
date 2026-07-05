from flask import Flask, render_template, request, jsonify
from groq import Groq

app = Flask(__name__)

# Paste your Groq API key between the quotes below
import os
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))
# This gives the bot context so it acts like a college FAQ assistant
SYSTEM_CONTEXT = """You are CampusBot, a friendly and helpful AI assistant for a college.
Answer student questions about admissions, fees, courses, hostel, and campus life.
Keep answers short, clear, and friendly. If you don't know something specific,
say so honestly instead of making up facts."""

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": SYSTEM_CONTEXT},
            {"role": "user", "content": user_message}
        ]
    )

    reply = response.choices[0].message.content

    return jsonify({
        "reply": reply
    })

if __name__ == "__main__":
    app.run(debug=False, port=5000)
