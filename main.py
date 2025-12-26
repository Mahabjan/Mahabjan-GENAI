from flask import Flask, request, jsonify, render_template
from google import genai
import os

# 1. Initialize the Gemini Client
# Replace with your actual API key
client = genai.Client(api_key="AIzaSyCJQEUaKDDUWuLi1ZozrKargbNk9VRIOfc")

app = Flask(__name__)

@app.route('/')
def home():
    # This serves your HTML file. 
    # Ensure your HTML file is named 'index.html' and inside a folder named 'templates'
    return render_template('index.html')

@app.route("/chat", methods=["POST"])
def chat():
    try:
        # 2. Get the user message from the frontend request
        data = request.get_json()
        user_message = data.get("message")
        
        if not user_message:
            return jsonify({"reply": "I didn't receive a message. Please try again!"}), 400

        # 3. Call Gemini API
        # Using a "System Instruction" style prefix helps keep the AI in "Placement Expert" mode
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=f"You are a professional Placement and Career Expert. User asks: {user_message}"
        )

        # 4. Return the response to the frontend
        return jsonify({"reply": response.text})

    except Exception as e:
        print(f"Server Error: {e}")
        return jsonify({"reply": "Internal server error. Please check your API key or connection."}), 500

if __name__ == "__main__":
    # 5. Run the app on port 5000
    app.run(port=5000, debug=True)