
from flask import Flask, render_template, request, jsonify, session
from chatbot import get_response, reset_memory

app = Flask(__name__)

app.secret_key = "anya-chatbot-secret-key"


@app.route("/")
def home():
    session["memory"] = {"last_topic": ""}
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"reply": "Heh? You didn't say anything!"})

    # Get this visitor's conversation memory
    memory = session.get("memory", {"last_topic": ""})

    # Generate Anya's reply
    bot_reply = get_response(user_message, memory)

    # Save updated memory
    session["memory"] = memory
    session.modified = True

    return jsonify({"reply": bot_reply})


@app.route("/clear", methods=["POST"])
def clear_chat():

    memory = {"last_topic": ""}
    reset_memory(memory)

    session["memory"] = memory
    session.modified = True

    return jsonify({"success": True})


if __name__ == "__main__":
    app.run(debug=True)
