#!/bin/bash

echo "🔍 Testing Medical Report Analyzer Services"
echo "==========================================="
echo ""

# Test Backend
echo "🔧 Backend API (port 8000):"
sleep 1
if python3 -c "import socket; s = socket.socket(); s.settimeout(1); result = s.connect_ex(('localhost', 8000)); s.close(); exit(result)" 2>/dev/null; then
    echo "✅ Backend is listening on port 8000"
else
    echo "❌ Backend is NOT responding on port 8000"
fi

# Test Frontend
echo ""
echo "🎨 Frontend Dev Server (port 5173):"
sleep 1
if python3 -c "import socket; s = socket.socket(); s.settimeout(1); result = s.connect_ex(('localhost', 5173)); s.close(); exit(result)" 2>/dev/null; then
    echo "✅ Frontend is listening on port 5173"
else
    echo "❌ Frontend is NOT responding on port 5173"
fi

echo ""
echo "📊 Logs:"
echo "--------"
echo "Backend log: tail -f backend.log"
echo "Frontend log: tail -f frontend.log"
echo ""
echo "🌐 Access Points:"
echo "-----------------"
echo "🔌 Backend API: http://localhost:8000"
echo "📖 API Docs: http://localhost:8000/api/v1/docs"
echo "🎨 Frontend: http://localhost:5173"
