from flask import Flask, render_template, request, jsonify
from google import genai

app = Flask(__name__)

# 🔐 Put your NEW regenerated API key here
client = genai.Client(api_key="AIzaSyCehlAEMSkmtEL2vCV_4ca2MAKgh62N7WI")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        user_message = data.get("message", "").strip()
        language = data.get("language", "English")

        if not user_message:
            return jsonify({"response": "⚠️ Please type a message."}), 400

        prompt = f"""
You are a helpful public health AI assistant.
Respond in {language}.
Keep answers short (2–3 sentences).
If emergency, advise consulting a doctor.

User Question: {user_message}
"""

        # 🔥 DO NOT CHANGE THIS MODEL NAME
        response = client.models.generate_content(
            model="models/gemini-2.0-flash",
            contents=prompt
        )

        return jsonify({"response": response.text})

    except Exception as e:
        return jsonify({"response": f"⚠️ Server error: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(debug=True)