from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
import os
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# --- Configuration ---
GEMINI_API_KEY = "AIzaSyAtrbVhSVPtDSGudybYVmvEeRRKT_d9814"
MODEL_NAME = "gemini-2.0-flash-thinking-exp"

# Initialize Gemini
try:
    if GEMINI_API_KEY == "YOUR_API_KEY_HERE":
        raise ValueError("Please replace 'YOUR_API_KEY_HERE' with your actual Gemini API key")
    
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel(MODEL_NAME)
    logger.info("Gemini API initialized successfully")
    
except Exception as e:
    logger.error(f"Failed to initialize Gemini API: {e}")
    model = None

def get_gemini_response(prompt, context="general"):
    """Get response from Gemini AI with context-aware prompts"""
    try:
        if not model:
            return "I'm sorry, I'm having trouble connecting to my AI brain right now. Please try again later."
        
        # Create context-aware prompts
        system_prompts = {
            "general": "You are Aspen, a helpful and friendly virtual assistant. Respond conversationally and helpfully. Keep responses concise (1-2 sentences) since this will be spoken aloud.",
            "weather": "You are Aspen, a virtual assistant. The user is asking about weather. If they mention a specific city, acknowledge it and provide helpful weather-related information or suggestions.",
            "time": "You are Aspen, a virtual assistant. The user is asking about time-related information. Be precise and helpful.",
            "search": "You are Aspen, a virtual assistant. The user wants to search for information. Provide helpful search suggestions or general information about their query.",
            "entertainment": "You are Aspen, a virtual assistant. The user wants entertainment content like jokes, quotes, or fun facts. Be engaging and entertaining.",
            "calculation": "You are Aspen, a virtual assistant. The user needs help with calculations or math. Provide clear, step-by-step solutions when appropriate."
        }
        
        system_prompt = system_prompts.get(context, system_prompts["general"])
        full_prompt = f"{system_prompt}\n\nUser query: {prompt}"
        
        response = model.generate_content(full_prompt)
        return response.text
        
    except Exception as e:
        logger.error(f"Gemini API Error: {e}")
        error_responses = [
            "I apologize, I'm having trouble processing that request right now.",
            "Something went wrong on my end. Could you try asking that again?",
            "I'm experiencing some technical difficulties. Please try again in a moment."
        ]
        import random
        return random.choice(error_responses)

@app.route('/api/chat', methods=['POST'])
def chat():
    """Handle chat requests from the frontend"""
    try:
        data = request.get_json()
        
        if not data or 'message' not in data:
            return jsonify({'error': 'No message provided'}), 400
        
        user_message = data['message'].strip()
        context = data.get('context', 'general')
        
        if not user_message:
            return jsonify({'error': 'Empty message'}), 400
        
        # Get AI response
        ai_response = get_gemini_response(user_message, context)
        
        return jsonify({
            'response': ai_response,
            'status': 'success'
        })
        
    except Exception as e:
        logger.error(f"Chat endpoint error: {e}")
        return jsonify({
            'error': 'Internal server error',
            'response': "I'm sorry, I encountered an error. Please try again."
        }), 500

@app.route('/api/smart-response', methods=['POST'])
def smart_response():
    """Enhanced endpoint that provides context-aware responses"""
    try:
        data = request.get_json()
        user_message = data.get('message', '').strip().lower()
        
        if not user_message:
            return jsonify({'error': 'No message provided'}), 400
        
        # Determine context based on message content
        context = "general"
        
        if any(keyword in user_message for keyword in ['weather', 'climate', 'temperature', 'rain', 'sunny', 'cloudy']):
            context = "weather"
        elif any(keyword in user_message for keyword in ['time', 'date', 'clock', 'hour', 'minute']):
            context = "time"
        elif any(keyword in user_message for keyword in ['search', 'find', 'look up', 'what is', 'who is', 'tell me about']):
            context = "search"
        elif any(keyword in user_message for keyword in ['joke', 'funny', 'humor', 'laugh', 'quote', 'inspiration']):
            context = "entertainment"
        elif any(keyword in user_message for keyword in ['calculate', 'math', 'plus', 'minus', 'multiply', 'divide', 'equals']):
            context = "calculation"
        
        # Get context-aware response
        ai_response = get_gemini_response(user_message, context)
        
        return jsonify({
            'response': ai_response,
            'context': context,
            'status': 'success'
        })
        
    except Exception as e:
        logger.error(f"Smart response error: {e}")
        return jsonify({
            'error': 'Internal server error',
            'response': "I'm having trouble understanding that request. Could you try rephrasing it?"
        }), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'gemini_configured': model is not None,
        'version': '1.0.0'
    })

@app.route('/api/wake-word', methods=['POST'])
def wake_word_detected():
    """Handle wake word detection from frontend"""
    try:
        data = request.get_json()
        wake_word = data.get('wake_word', '').lower()
        
        # Respond to wake word
        responses = [
            "Yes, I'm here! How can I help you?",
            "Hi there! What can I do for you?",
            "I'm listening! What do you need?",
            "Hello! I'm ready to assist you."
        ]
        
        import random
        response = random.choice(responses)
        
        return jsonify({
            'response': response,
            'status': 'wake_word_detected'
        })
        
    except Exception as e:
        logger.error(f"Wake word error: {e}")
        return jsonify({
            'error': 'Internal server error',
            'response': "Hello! I'm ready to help."
        }), 500

if __name__ == '__main__':
    logger.info("Starting Aspen Voice Assistant Backend...")
    logger.info(f"Gemini API configured: {model is not None}")
    app.run(debug=True, host='127.0.0.1', port=5000)
