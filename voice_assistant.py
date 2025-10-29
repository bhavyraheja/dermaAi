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
    if GEMINI_API_KEY == "AIzaSyB0ShbUKVZwSg8sxf8HM8Fch_HMEyqZGs0":
        raise ValueError("Please replace 'AIzaSyB0ShbUKVZwSg8sxf8HM8Fch_HMEyqZGs0' with your actual Gemini API key")
    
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
        
        # Create context-aware prompts for healthcare AI
        system_prompts = {
            "general": "You are Aspen, a healthcare AI assistant. Provide helpful health information and guidance. Keep responses crisp and concise (3-4 sentences maximum). Always remind users to consult healthcare professionals for serious concerns.",
            "symptoms": "You are Aspen, a healthcare AI assistant. The user is describing symptoms. Provide general information about possible causes and suggest when to seek medical attention. Keep responses to 3-4 sentences and always recommend consulting a healthcare professional for diagnosis.",
            "medication": "You are Aspen, a healthcare AI assistant. The user is asking about medications. Provide general information about usage, side effects, or interactions. Keep responses to 3-4 sentences and always emphasize consulting a pharmacist or doctor.",
            "wellness": "You are Aspen, a healthcare AI assistant. The user is asking about wellness, fitness, or healthy lifestyle topics. Provide practical tips and advice. Keep responses to 3-4 sentences maximum.",
            "mental_health": "You are Aspen, a healthcare AI assistant. The user is discussing mental health concerns. Provide supportive information and coping strategies. Keep responses to 3-4 sentences and suggest professional help when appropriate.",
            "nutrition": "You are Aspen, a healthcare AI assistant. The user is asking about nutrition or diet. Provide evidence-based nutritional guidance. Keep responses to 3-4 sentences maximum.",
            "emergency": "You are Aspen, a healthcare AI assistant. This appears to be an emergency situation. Immediately advise calling emergency services (911) or visiting the nearest emergency room. Keep response to 2-3 sentences and prioritize urgent care."
        }
        
        system_prompt = system_prompts.get(context, system_prompts["general"])
        full_prompt = f"{system_prompt}\n\nUser query: {prompt}"
        
        response = model.generate_content(full_prompt)
        return response.text
        
    except Exception as e:
        logger.error(f"Gemini API Error: {e}")
        error_responses = [
            "I'm sorry, I'm having trouble accessing my healthcare database right now. Please try again shortly.",
            "I'm experiencing technical difficulties. For urgent health concerns, please contact your healthcare provider directly.",
            "Something went wrong on my end. Please rephrase your health question and try again."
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
        
        # Determine healthcare context based on message content
        context = "general"
        
        # Emergency keywords - highest priority
        if any(keyword in user_message for keyword in ['emergency', 'urgent', 'chest pain', 'heart attack', 'stroke', 'bleeding', 'unconscious', 'difficulty breathing', 'severe pain', 'poisoning']):
            context = "emergency"
        # Symptoms
        elif any(keyword in user_message for keyword in ['pain', 'ache', 'fever', 'headache', 'nausea', 'cough', 'cold', 'flu', 'symptom', 'sick', 'hurt', 'sore', 'dizzy', 'tired', 'fatigue']):
            context = "symptoms"
        # Medication
        elif any(keyword in user_message for keyword in ['medicine', 'medication', 'pill', 'drug', 'prescription', 'dosage', 'side effect', 'interaction', 'pharmacy']):
            context = "medication"
        # Mental health
        elif any(keyword in user_message for keyword in ['stress', 'anxiety', 'depression', 'mental health', 'mood', 'panic', 'worried', 'sad', 'overwhelmed', 'therapy']):
            context = "mental_health"
        # Nutrition
        elif any(keyword in user_message for keyword in ['diet', 'nutrition', 'food', 'eat', 'vitamin', 'calories', 'weight', 'healthy eating', 'meal', 'nutrient']):
            context = "nutrition"
        # Wellness
        elif any(keyword in user_message for keyword in ['exercise', 'fitness', 'workout', 'health', 'wellness', 'sleep', 'lifestyle', 'prevention', 'healthy']):
            context = "wellness"
        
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
            'response': "I'm having trouble processing your health query. Please try rephrasing your question or contact a healthcare professional if urgent."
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
        
        # Respond to wake word - healthcare focused
        responses = [
            "Hello! I'm your healthcare assistant. How can I help with your health today?",
            "Hi there! What health questions can I assist you with?",
            "I'm here to help with your healthcare needs. What's on your mind?",
            "Ready to assist with your health and wellness. How can I help?"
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
