from flask import Flask, request, jsonify
from flask_cors import CORS
import random
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)  # Allow frontend to connect

# Simple AI responses (replace with real AI API later)
AI_RESPONSES = [
    "That's interesting! Tell me more.",
    "I understand. What do you think about that?",
    "Great question! Let me think...",
    "Hmm, that's a good point.",
    "Thanks for sharing that with me!",
    "I see what you mean.",
    "That's helpful information."
]

@app.route('/')
def home():
    return "AI Chat Bot Backend is running!"

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_message = data.get('message', '').lower()
        
        # Simple response logic (expand this)
        if 'hello' in user_message or 'hi' in user_message:
            response = "Hello! How can I help you today? 😊"
        elif 'how are you' in user_message:
            response = "I'm doing great, thanks for asking! How about you?"
        elif 'bye' in user_message:
            response = "Goodbye! Have a great day! 👋"
        else:
            response = random.choice(AI_RESPONSES)
        
        return jsonify({
            'response': response,
            'timestamp': '2026-03-29 10:30:00'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)