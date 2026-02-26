#!/bin/bash

# Medical Report Analyzer - Full Stack Setup and Run

echo "🚀 Medical Report Analyzer - Full Stack Startup"
echo "=============================================="

BACKEND_DIR="./backend"
FRONTEND_DIR="./frontend"

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo "📦 Backend Setup..."
if [ ! -d "$BACKEND_DIR/venv" ]; then
    echo "Creating backend virtual environment..."
    cd "$BACKEND_DIR"
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    deactivate
    cd ..
    echo "✅ Backend environment created"
else
    echo "✅ Backend environment already exists"
fi

echo ""
echo "📦 Frontend Setup..."
if [ ! -d "$FRONTEND_DIR/node_modules" ]; then
    echo "Installing frontend dependencies..."
    cd "$FRONTEND_DIR"
    npm install
    cd ..
    if [ -d "$FRONTEND_DIR/node_modules" ]; then
        echo "✅ Frontend dependencies installed"
    else
        echo -e "${RED}⚠️  Frontend npm install had issues${NC}"
    fi
else
    echo "✅ Frontend dependencies already installed"
fi

echo ""
echo -e "${YELLOW}Starting services...${NC}"
echo ""

# Start backend in background with proper venv activation
echo "🔧 Starting Backend (port 8000)..."
cd "$BACKEND_DIR"
source venv/bin/activate
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 > ../backend.log 2>&1 &
BACKEND_PID=$!
deactivate
cd ..
sleep 2
echo -e "${GREEN}Backend started (PID: $BACKEND_PID)${NC}"

# Start frontend in background
echo "🎨 Starting Frontend (port 5173)..."
cd "$FRONTEND_DIR"
npm run dev > ../frontend.log 2>&1 &
FRONTEND_PID=$!
cd ..
sleep 3
echo -e "${GREEN}Frontend started (PID: $FRONTEND_PID)${NC}"

echo ""
echo -e "${GREEN}✅ Services Started!${NC}"
echo ""
echo "🌐 Frontend:    http://localhost:5173"
echo "🔌 Backend API: http://localhost:8000"
echo "📖 API Docs:    http://localhost:8000/api/v1/docs"
echo ""
echo "📋 Logs:"
echo "   Backend:  tail -f backend.log"
echo "   Frontend: tail -f frontend.log"
echo ""
echo "Press Ctrl+C to stop all services"
echo ""

# Wait for both processes
wait $BACKEND_PID $FRONTEND_PID
