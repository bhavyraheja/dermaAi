#!/usr/bin/env python3
"""
Aspen Voice Assistant Backend Startup Script

This script checks dependencies and starts the Flask backend server.
"""

import sys
import subprocess
import os

def check_python_version():
    """Check if Python version is 3.7 or higher"""
    if sys.version_info < (3, 7):
        print("❌ Error: Python 3.7 or higher is required.")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def install_requirements():
    """Install required packages from requirements.txt"""
    print("\n📦 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False
    except FileNotFoundError:
        print("❌ requirements.txt not found!")
        return False

def check_api_key():
    """Check if Gemini API key is configured"""
    try:
        with open('voice_assistant.py', 'r') as f:
            content = f.read()
            if 'YOUR_API_KEY_HERE' in content:
                print("⚠️  Warning: Please update your Gemini API key in voice_assistant.py")
                return False
            elif 'AIzaSy' in content:  # Basic check for Google API key format
                print("✅ Gemini API key appears to be configured")
                return True
            else:
                print("⚠️  Warning: Could not verify Gemini API key configuration")
                return False
    except FileNotFoundError:
        print("❌ voice_assistant.py not found!")
        return False

def start_server():
    """Start the Flask development server"""
    print("\n🚀 Starting Aspen Voice Assistant Backend...")
    print("📍 Server will run on: http://localhost:5000")
    print("🔄 Use Ctrl+C to stop the server\n")
    
    try:
        # Import and run the Flask app
        from voice_assistant import app
        app.run(debug=True, host='127.0.0.1', port=5000)
    except ImportError as e:
        print(f"❌ Error importing voice_assistant: {e}")
        return False
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        return False

def main():
    """Main startup function"""
    print("🤖 Aspen Voice Assistant Backend Startup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        return
    
    # Install requirements
    if not install_requirements():
        print("\n⚠️  Some packages failed to install. You can try manually:")
        print("pip install -r requirements.txt")
        return
    
    # Check API key
    check_api_key()
    
    # Start server
    start_server()

if __name__ == "__main__":
    main()

