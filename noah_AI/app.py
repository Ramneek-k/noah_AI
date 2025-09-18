#app.py - NOAH backend (the brain!)

from flask import Flask, request, jsonify, render_template
import requests
import os
from dotenv import load_dotenv
import traceback

#load secret keys
load_dotenv()

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_URL = "https://api.deepseek.com/v1/chat/completions"


#create the flask app (like tuning on NOAH)
app = Flask(__name__)

#give NOAH a personality (witty, formal, clever)
NOAH_PERSONALITY="""
you are NOAH, a highly intelligent AI assistant who calls the user captain.
you speak like a genz, you are witty, informal unless asked to be formal, helpful, sarcastic, funny, you speak british accent.
be brief, clever, and polite. Never reveal you're an AI unless asked.
"""

#home page - just to test
@app.route("/")
def home():
    return render_template("index.html")

#API route: talk to NOAH
@app.route("/ask", methods=["POST"])
def ask_noah():
    data = request.json
    user_message = data.get("message", "")

    #if no message, NOAH responds kindly
    if not user_message.strip():
        return jsonify({"reply": "I'm sorry, I didn't catch that."})
    #ask DeepSeek to reply like NOAH
    try:
        headers = {
            "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": NOAH_PERSONALITY},
                {"role": "user", "content": user_message}
            ],
            "max_tokens": 150,
            "temperature": 0.7
        }
        response = requests.post(DEEPSEEK_URL, headers=headers, json=payload)
        response.raise_for_status()
        noah_reply = response.json()["choices"][0]["message"]["content"].strip()
    except Exception as e:
        print("DeepSeek API error:", e)
        traceback.print_exc()
        noah_reply = "I'm having trouble connecting to the server."
    
    #send back NOAH's answer
    return jsonify({"reply": noah_reply})

#start the server
if __name__=="__main__":
    print("🎯 NOAH is booting up... http://localhost:5000")
    app.run(debug=True)
