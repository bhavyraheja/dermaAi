# 🤖 Aspen Voice Assistant - Python Backend Integration

This enhanced version of Aspen integrates a Python backend with Gemini AI for intelligent responses instead of hardcoded responses in JavaScript.

## 🌟 Features

- **Python Backend**: Flask server handling AI requests
- **Context-Aware Responses**: Intelligent response generation based on context
- **Wake Word Detection**: Responds to "Aspen", "Hey Aspen", "Hi Aspen"
- **Enhanced Error Handling**: Better error messages and fallback responses
- **Health Monitoring**: Backend health checks and status monitoring

## 🚀 Quick Start

### 1. Install Python Dependencies

```bash
# Option 1: Use the startup script (recommended)
python start_backend.py

# Option 2: Manual installation
pip install -r requirements.txt
```

### 2. Configure Your Gemini API Key

1. Get a free Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Open `voice_assistant.py`
3. Replace `YOUR_API_KEY_HERE` with your actual API key:

```python
GEMINI_API_KEY = "your_actual_api_key_here"
```

### 3. Start the Backend Server

```bash
# Option 1: Use the startup script
python start_backend.py

# Option 2: Run directly
python voice_assistant.py
```

The server will start on `http://localhost:5000`

### 4. Open the Web Interface

1. Open `index.html` in your web browser
2. Click the microphone button
3. Start talking to Aspen!

## 🗣️ Voice Commands

### Wake Words
- "Aspen"
- "Hey Aspen"
- "Hi Aspen"

### Weather Commands
- "Climate [city name]" or "Weather [city name]"
- "What's the weather like?"

### Entertainment
- "Tell me a joke"
- "Give me a quote"
- "Random image"
- "Recipe"
- "Trivia question"

### Information & Search
- "What is [topic]?"
- "Who is [person]?"
- "Summary of [topic]"
- "Tell me about [topic]"

### Time & Date
- "What time is it?"
- "Current time"
- "What's today's date?"

### Navigation
- "Open YouTube"
- "Find on YouTube [search term]"
- "Open Google"
- "Open Instagram"
- "Where is [location]?"

### Math & Calculations
- "Calculate 15 + 25"
- "What's 10 times 5?"
- Any math expression

### Conversational
- Any general question or conversation starter
- "How are you?"
- "Tell me something interesting"

## 🔧 Technical Details

### Backend Architecture

- **Flask Server**: Handles API requests from the frontend
- **Gemini Integration**: Uses Google's Gemini AI for intelligent responses
- **Context Processing**: Determines response context based on user input
- **CORS Enabled**: Allows cross-origin requests from the web interface

### API Endpoints

- `GET /api/health` - Health check
- `POST /api/chat` - Basic chat functionality
- `POST /api/smart-response` - Context-aware responses
- `POST /api/wake-word` - Wake word handling

### Context Types

The system automatically detects context for better responses:

- `general` - Default conversational context
- `weather` - Weather-related queries
- `time` - Time and date queries
- `search` - Information lookup requests
- `entertainment` - Jokes, quotes, fun content
- `calculation` - Math and calculation requests

## 🛠️ Troubleshooting

### Backend Won't Start

1. **Check Python Version**: Requires Python 3.7+
   ```bash
   python --version
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Check API Key**: Ensure your Gemini API key is correctly configured

### Frontend Can't Connect

1. **Verify Backend is Running**: Check `http://localhost:5000/api/health`
2. **Check CORS**: Make sure you're opening the HTML file properly
3. **Browser Console**: Check for any JavaScript errors

### No Voice Recognition

1. **Browser Permissions**: Allow microphone access
2. **HTTPS**: Some browsers require HTTPS for microphone access
3. **Supported Browsers**: Chrome, Firefox, Safari, Edge

### API Errors

1. **Invalid API Key**: Double-check your Gemini API key
2. **Rate Limits**: Wait a moment if you hit rate limits
3. **Network Issues**: Check your internet connection

## 📁 Project Structure

```
aspen-voice-assistant/
├── ASPEN-main/
│   ├── app.js              # Updated JavaScript with backend integration
│   ├── index.html          # Web interface
│   ├── style.css           # Styling
│   └── ...other files
├── voice_assistant.py      # Python Flask backend
├── requirements.txt        # Python dependencies
├── start_backend.py        # Startup script
└── BACKEND_README.md       # This file
```

## 🔐 Security Notes

- **API Key Security**: Never commit API keys to version control
- **Local Development**: This setup is for local development only
- **Production**: For production, use environment variables for API keys

## 🆕 What's New

### Advantages Over Original Version

1. **Smarter Responses**: Uses Gemini AI instead of hardcoded responses
2. **Context Awareness**: Responds appropriately based on query type
3. **Better Error Handling**: More informative error messages
4. **Wake Word Support**: Responds to name recognition
5. **Enhanced Commands**: More natural language processing
6. **Scalable Architecture**: Easy to add new features

### Key Improvements

- Python backend handles complex AI processing
- JavaScript frontend focuses on speech recognition and UI
- Context-aware response generation
- Better error recovery and user feedback
- Health monitoring and status checks

## 🤝 Contributing

Feel free to contribute by:
- Adding new voice commands
- Improving context detection
- Enhancing error handling
- Adding new features

## 📝 License

This project is open source. Use responsibly and follow Google's API usage guidelines.

---

**Happy Chatting with Aspen! 🚀**

