# Medical Report Analyzer - Backend

AI-powered medical report analysis system built with FastAPI.

## Features

- **Medical Report Upload**: Upload PDF, JPG, PNG medical reports
- **OCR Text Extraction**: Extract text from medical images using Tesseract
- **Health Analysis**: AI-based health condition assessment
- **Statistical Analysis**: Generate detailed statistical summaries
- **Health Metrics Extraction**: Extract vital signs and test results
- **Risk Assessment**: Identify potential health risks
- **Recommendations**: Generate personalized health recommendations

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── api/
│       └── v1/
│           ├── endpoints/
│           │   ├── health.py
│           │   ├── reports.py
│           │   └── users.py
│           └── router.py
├── core/
│   ├── config.py
│   └── database.py
├── ml/
│   ├── preprocessor.py
│   ├── analyzer.py
│   └── __init__.py
├── models/
│   ├── base.py
│   ├── user.py
│   ├── report.py
│   ├── analysis.py
│   └── __init__.py
├── schemas/
│   ├── user.py
│   └── report.py
├── utils/
│   ├── file_handler.py
│   └── __init__.py
├── .env
├── requirements.txt
└── README.md
```

## Setup Instructions

### Prerequisites

- Python 3.9+
- PostgreSQL 12+
- Tesseract OCR

### Installation

1. **Clone the repository**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Tesseract OCR**
   
   **macOS:**
   ```bash
   brew install tesseract
   ```
   
   **Ubuntu/Debian:**
   ```bash
   sudo apt-get install tesseract-ocr
   ```
   
   **Windows:**
   Download from: https://github.com/UB-Mannheim/tesseract/wiki

5. **Setup PostgreSQL**
   ```bash
   createdb medical_report_db
   ```

6. **Configure environment**
   - Edit `.env` file with your configuration
   - Update `DATABASE_URL` with your PostgreSQL credentials

7. **Run migrations**
   ```bash
   alembic upgrade head
   ```

8. **Start the server**
   ```bash
   uvicorn app.main:app --reload
   ```

   The API will be available at `http://localhost:8000`

## API Documentation

- **Swagger UI**: http://localhost:8000/api/v1/docs
- **ReDoc**: http://localhost:8000/api/v1/redoc

## API Endpoints

### Health Endpoints
- `GET /api/v1/health/status` - Health check status
- `GET /api/v1/health/ready` - Readiness check

### User Endpoints
- `POST /api/v1/users/register` - Register new user
- `GET /api/v1/users/{user_id}` - Get user info
- `PUT /api/v1/users/{user_id}` - Update user
- `DELETE /api/v1/users/{user_id}` - Delete user

### Report Endpoints
- `POST /api/v1/reports/upload` - Upload medical report
- `GET /api/v1/reports/user/{user_id}` - Get user's reports
- `GET /api/v1/reports/{report_id}` - Get report details
- `GET /api/v1/reports/{report_id}/analysis` - Get health assessment
- `DELETE /api/v1/reports/{report_id}` - Delete report

## Technologies Used

- **FastAPI**: Modern Python web framework
- **SQLAlchemy**: SQL toolkit and ORM
- **PostgreSQL**: Database
- **Pydantic**: Data validation
- **Tesseract OCR**: Text extraction from images
- **OpenCV**: Image processing
- **NumPy/Pandas**: Data analysis
- **Scikit-learn**: Machine learning
- **Plotly/Matplotlib**: Data visualization

## Development

### Code Style
- Follow PEP 8
- Use Black for formatting
- Use Flake8 for linting

### Testing
```bash
pytest
```

### Format Code
```bash
black .
```

### Lint Code
```bash
flake8 .
```

## License

MIT License
