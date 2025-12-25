#!/usr/bin/env python3
"""
Signature Verification Web Application
Main entry point for the application
"""

import sys
import os

# Add the backend directory to the Python path
backend_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend')
sys.path.insert(0, backend_dir)

# Import and run the Flask application
from app import app

if __name__ == '__main__':
    print("🚀 Starting Signature Verification Application...")
    print("📁 Backend: backend/")
    print("🎨 Frontend: frontend/")
    print("🌐 Server will be available at: http://127.0.0.1:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)