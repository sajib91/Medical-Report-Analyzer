# 🚀 Quick Start Guide

Get the Medical Report Analyzer up and running in 5 minutes!

## System Requirements

- Python 3.9+
- Node.js 16+
- PostgreSQL 12+
- Git

## Step 1: Extract and Setup Project

```bash
# Navigate to project directory
cd medical-report-analyzer
```

## Step 2: Backend Setup (Terminal 1)

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
source venv/bin/activate
# On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# For macOS: Install Tesseract OCR
brew install tesseract

# For Ubuntu/Debian: Install Tesseract OCR
sudo apt-get install tesseract-ocr

# Create PostgreSQL database
createdb medical_report_db

# Update .env file with your settings
nano .env

# Start the backend server
python -m uvicorn app.main:app --reload
```

The backend will be available at: **http://localhost:8000**
API Documentation: **http://localhost:8000/api/v1/docs**

## Step 3: Frontend Setup (Terminal 2)

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Create environment file
cp .env.example .env.local

# Start development server
npm run dev
```

The frontend will be available at: **http://localhost:5173**

## 🎯 Using the Application

### 1. Home Page
- Visit http://localhost:5173
- Learn about features
- Click "Get Started"

### 2. Upload Report
- Go to Upload page
- Drag and drop or select medical report (PDF/JPG/PNG)
- Fill in patient information (optional)
- Click "Analyze Report"

### 3. View Analysis
- Dashboard shows:
  - Health status (Normal/Mild/Moderate/Severe/Critical)
  - Key metrics extracted from report
  - Statistical analysis
  - Health recommendations
  - Visual charts and trends

### 4. Manage Reports
- View all uploaded reports
- See analysis results
- Delete reports

## 📊 Testing the API

### Using cURL

```bash
# Health check
curl http://localhost:8000/api/v1/health/status

# Upload report
curl -X POST http://localhost:8000/api/v1/reports/upload \
  -F "user_id=1" \
  -F "file=@/path/to/report.pdf"

# Get user reports
curl http://localhost:8000/api/v1/reports/user/1

# Get report details
curl http://localhost:8000/api/v1/reports/1

# Get health assessment
curl http://localhost:8000/api/v1/reports/1/analysis
```

### Using Swagger UI
1. Open http://localhost:8000/api/v1/docs
2. Try out endpoints interactively

## ⚙️ Configuration

### Backend Environment Variables

Edit `backend/.env`:

```env
# Basic Settings
ENVIRONMENT=development
PROJECT_NAME="Medical Report Analyzer"
PROJECT_VERSION=1.0.0
API_V1_STR=/api/v1

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/medical_report_db
DATABASE_ECHO=false

# Server
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
SERVER_RELOAD=true

# Security
SECRET_KEY=your-secret-key-min-32-characters
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# File Upload
MAX_UPLOAD_SIZE=52428800  # 50MB
ALLOWED_EXTENSIONS=pdf,jpg,jpeg,png,dcm
UPLOAD_DIR=./uploads

# ML Models
MODEL_PATH=./models/trained_models
TESSERACT_PATH=/usr/local/bin/tesseract  # macOS
# TESSERACT_PATH=C:\Program Files\Tesseract-OCR\tesseract.exe  # Windows
```

### Frontend Environment Variables

Edit `frontend/.env.local`:

```env
VITE_API_URL=http://localhost:8000/api/v1
```

## 🐛 Troubleshooting

### Backend Issues

**ImportError: No module named 'tesseract'**
```bash
# macOS
brew install tesseract

# Ubuntu/Debian
sudo apt-get install tesseract-ocr

# Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki
```

**PostgreSQL Connection Error**
```bash
# Check PostgreSQL is running
psql --version

# Create database if missing
createdb medical_report_db
```

**Port 8000 Already in Use**
```bash
# Change port in .env
SERVER_PORT=8001

# Then run with different port
python -m uvicorn app.main:app --port 8001 --reload
```

### Frontend Issues

**Node modules errors**
```bash
# Clear node_modules and reinstall
rm -rf node_modules package-lock.json
npm install
```

**Port 5173 Already in Use**
```bash
# Kill process using port
lsof -ti:5173 | xargs kill -9

# Or change port in vite.config.js
```

## 📚 Documentation

- [Main README](./README.md) - Project overview
- [Backend README](./backend/README.md) - Backend documentation
- [Frontend README](./frontend/README.md) - Frontend documentation
- [Structure Guide](./STRUCTURE.md) - Project structure details
- [API Docs](http://localhost:8000/api/v1/docs) - Interactive API documentation

## 💡 Sample Medical Data

For testing, you can create sample data:

### Sample Patient Metrics
```
Blood Pressure: 120/80 mmHg
Glucose: 95 mg/dL
Hemoglobin: 14.5 g/dL
Cholesterol: 180 mg/dL
Heart Rate: 72 bpm
Temperature: 37°C
```

### Sample Report Format
Create a text file with medical values for testing OCR:

```
BLOOD TEST REPORT
Date: 2024-02-25

Blood Pressure: 125/82 mmHg
FBS Glucose: 110 mg/dL
Hemoglobin: 13.8 g/dL
Total Cholesterol: 200 mg/dL
HDL: 45 mg/dL
LDL: 130 mg/dL
Triglycerides: 150 mg/dL
WBC: 7.2 x10^9/L
Platelets: 250 x10^9/L
Sodium: 140 mEq/L
Potassium: 4.0 mEq/L
```

## 🎨 UI Preview

### Home Page Features
- Hero section with call-to-action
- Feature cards highlighting capabilities
- How it works section
- Technology showcase
- Footer with links

### Upload Page Features
- Drag-and-drop file upload
- File type validation
- Patient information form
- Processing indicator
- File preview

### Dashboard Features
- Health status card
- Key metrics display
- Statistical analysis
- Interactive charts
- Health recommendations
- Report summary

### Reports Page Features
- Report history list
- Status indicators
- Quick view/delete actions
- Date tracking
- File information

## 🔐 Security Notes

1. Change `SECRET_KEY` in production
2. Use strong database password
3. Enable HTTPS in production
4. Set `ENVIRONMENT=production`
5. Configure proper CORS origins
6. Implement user authentication
7. Use environment variables for secrets
8. Enable database SSL connection
9. Set up rate limiting
10. Use API authentication tokens

## 📞 Support

For issues or questions:
1. Check troubleshooting section
2. Review documentation
3. Check API logs for errors
4. Verify all prerequisites are installed

## 🎓 Learning Resources

- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [React Documentation](https://react.dev/)
- [Tailwind CSS](https://tailwindcss.com/docs)
- [SQLAlchemy](https://docs.sqlalchemy.org/)
- [PostgreSQL Tutorial](https://www.postgresql.org/docs/)

## 🚀 Next Steps

1. Upload your first medical report
2. Explore the analysis results
3. Customize recommendations
4. Add more medical metrics
5. Integrate with healthcare systems
6. Deploy to production

## ✨ Tips

- Keep API documentation open during development
- Use Swagger UI to test endpoints
- Monitor backend logs for errors
- Use browser DevTools for frontend debugging
- Enable database echo for SQL debugging
- Test with different file formats

---

**Happy Analyzing! 🏥**
