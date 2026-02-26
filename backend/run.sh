#!/bin/bash

# Medical Report Analyzer - Start Backend Server

echo "🚀 Starting Medical Report Analyzer Backend..."
echo "=============================================="

# Navigate to backend directory
cd "$(dirname "$0")"

# Activate virtual environment
source venv/bin/activate

# Check if Tesseract is installed
if ! command -v tesseract &> /dev/null
then
    echo "⚠️  Tesseract OCR not found. Installing..."
    echo "On macOS: brew install tesseract"
    echo "On Ubuntu/Debian: sudo apt-get install tesseract-ocr"
fi

echo ""
echo "📊 Starting FastAPI server..."
echo ""

# Start the server
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

echo ""
echo "API Documentation:"
echo "  Swagger UI: http://localhost:8000/api/v1/docs"
echo "  ReDoc: http://localhost:8000/api/v1/redoc"
