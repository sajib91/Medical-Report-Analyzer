#!/bin/bash

# Medical Report Analyzer - Backend Setup Script

echo "🏥 Medical Report Analyzer - Backend Setup"
echo "=========================================="

# Navigate to backend directory
cd "$(dirname "$0")"

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "To start the backend server:"
echo "  1. Activate venv: source venv/bin/activate"
echo "  2. Run: python -m uvicorn app.main:app --reload"
echo ""
echo "API will be available at: http://localhost:8000"
echo "API Docs at: http://localhost:8000/api/v1/docs"
