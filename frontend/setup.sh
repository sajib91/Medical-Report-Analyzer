#!/bin/bash

# Medical Report Analyzer - Frontend Setup and Run

echo "🎨 Medical Report Analyzer - Frontend Setup"
echo "=========================================="

# Navigate to frontend directory
cd "$(dirname "$0")"

# Check Node.js installation
if ! command -v node &> /dev/null
then
    echo "❌ Node.js not found. Please install Node.js from https://nodejs.org"
    exit 1
fi

echo "✅ Node.js version: $(node --version)"
echo "✅ npm version: $(npm --version)"
echo ""

# Install dependencies
echo "📥 Installing dependencies..."
npm install

# Create .env.local if it doesn't exist
if [ ! -f ".env.local" ]; then
    echo "📝 Creating .env.local from template..."
    cp .env.example .env.local
fi

echo ""
echo "✅ Frontend setup complete!"
echo ""
echo "To start the development server:"
echo "  npm run dev"
echo ""
echo "Frontend will be available at: http://localhost:5173"
