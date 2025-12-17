from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import os
import requests

load_dotenv()

app = Flask(__name__)

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

@app.route("/")
def home():
    return render_template("landing.html")

@app.route("/chat")
def chat():
    return render_template("chat.html")

@app.route("/get", methods=["POST"])
def chatbot_reply():
    user_msg = request.form.get("msg")

    if not user_msg or not user_msg.strip():
        return jsonify({"reply": "Please enter a valid message."})

    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
                "HTTP-Referer": "http://localhost:5000",
                "X-Title": "GEHU AI Chatbot"
            },
            json={
                "model": "openai/gpt-3.5-turbo",
                "messages": [
                    {
                        "role": "system",
                        "content": "You are a GEHU Bhimtal university helpdesk assistant. Provide accurate, helpful information about Graphic Era Hill University, Bhimtal Campus. Established in 2011, located in Bhimtal, Uttarakhand on a 25-acre campus. Chancellor: Dr. L.M. Thakur. Programs: B.Tech (CSE, ECE, ME, CE), M.Tech, MBA, MCA, BBA, BCA, B.Sc (IT, PCM), M.Sc, B.Com, M.Com. Course fees: B.Tech ₹2,50,000/year, M.Tech ₹3,00,000/year, MBA ₹2,00,000/year, MCA ₹1,50,000/year, BBA ₹1,00,000/year, BCA ₹1,20,000/year. Bus services: Multiple buses from Haldwani, Kathgodam, Ramnagar, Nainital. Timings: 7 AM to 8 PM. Seat availability varies daily. Hostel: Separate for boys/girls, ₹40,000-60,000/year including meals. Contact: admissions@gehu.ac.in, +91-135-2642727. Website: www.gehu.ac.in. Exam dates: As per academic calendar. Admission: Online application, merit-based with entrance for some programs. Facilities: Library, labs, sports, cafeteria, medical center. Answer clearly and politely, provide specific details."
                    },
                    {
                        "role": "user",
                        "content": user_msg
                    }
                ],
                "max_tokens": 300
            },
            timeout=60
        )

        data = response.json()

        if "choices" in data:
            return jsonify({"reply": data["choices"][0]["message"]["content"]})
        else:
            return jsonify({"reply": "⚠️ AI is busy. Please try again."})

    except Exception as e:
        print("AI ERROR:", e)
        return jsonify({"reply": "⚠️ AI service temporarily unavailable."})

if __name__ == "__main__":
    app.run(debug=True)
