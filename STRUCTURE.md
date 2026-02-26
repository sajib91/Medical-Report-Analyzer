# Project Structure Documentation

## Overview

The Medical Report Analyzer is a full-stack application combining AI/ML backend with a modern React frontend for analyzing medical reports and providing health insights.

## Directory Breakdown

### Backend (`/backend`)

#### Core Application (`/backend/app`)
- **main.py** - FastAPI application instance with middleware configuration and startup/shutdown events
- **api/v1/router.py** - API v1 router combining all endpoint routers
- **api/v1/endpoints/** - Endpoint modules:
  - `health.py` - Health check endpoints
  - `users.py` - User CRUD operations
  - `reports.py` - Report upload and analysis endpoints

#### Core Configuration (`/backend/core`)
- **config.py** - Pydantic settings for application configuration
- **database.py** - SQLAlchemy engine, session factory, and database initialization

#### Database Models (`/backend/models`)
- **base.py** - Base model class and timestamp mixin
- **user.py** - User model with relationships
- **report.py** - Medical report model with status enums
- **analysis.py** - Analysis results model

#### Machine Learning (`/backend/ml`)
- **preprocessor.py** - ReportPreprocessor class for OCR and text extraction
  - Image preprocessing
  - OCR with Tesseract
  - Medical value extraction via regex
  - Text cleaning
- **analyzer.py** - HealthAnalyzer class for health assessment
  - Health condition assessment
  - Statistical analysis
  - Risk factor identification
  - Recommendation generation

#### Data Validation (`/backend/schemas`)
- **user.py** - Pydantic schemas for user requests/responses
- **report.py** - Pydantic schemas for report operations

#### Utilities (`/backend/utils`)
- **file_handler.py** - FileHandler class for file operations
  - Save uploaded files
  - Validate file types and sizes
  - Delete files

#### Configuration Files
- **.env** - Environment variables
- **requirements.txt** - Python dependencies
- **README.md** - Backend documentation

### Frontend (`/frontend`)

#### Components (`/frontend/src/components`)
- **Cards.jsx** - Reusable card components:
  - HealthStatus - Health status display
  - MetricCard - Individual metric display
  - RecommendationCard - Health recommendations
  - StatisticBox - Statistical data display
- **Charts.jsx** - Data visualization components:
  - HistogramChart - Bar charts for distributions
  - TrendChart - Line charts for trends
  - HealthCategoryPie - Pie chart for categories
- **FormElements.jsx** - Form components:
  - FileUpload - Drag-and-drop file upload
  - Alert - Alert/notification component
  - LoadingSpinner - Loading indicator
- **Layout.jsx** - Layout components:
  - Navbar - Navigation bar
  - Footer - Footer component

#### Pages (`/frontend/src/pages`)
- **Home.jsx** - Landing page with hero section and features
- **Upload.jsx** - Report upload page with form
- **Dashboard.jsx** - Analysis dashboard with visualizations
- **Reports.jsx** - Report history and management

#### Services (`/frontend/src/services`)
- **api.js** - Axios instance with interceptors and API methods:
  - reportService - Report operations
  - userService - User operations
  - healthService - Health check

#### State Management (`/frontend/src`)
- **store.js** - Zustand stores:
  - useStore - User auth state
  - useReportStore - Report data state

#### Styling and Configuration
- **index.css** - Global styles with Tailwind directives
- **tailwind.config.js** - Tailwind CSS configuration
- **postcss.config.js** - PostCSS configuration
- **vite.config.js** - Vite build configuration
- **App.jsx** - Main app component with routing
- **main.jsx** - React entry point

#### Configuration Files
- **package.json** - Node.js dependencies and scripts
- **.env.example** - Environment variables template
- **.gitignore** - Git ignore rules
- **README.md** - Frontend documentation

### Root Level
- **README.md** - Main project documentation
- **.gitignore** - Root level git ignore

## Data Flow

### Report Upload Flow
1. User selects file in Frontend (`Upload.jsx`)
2. Frontend sends to Backend (`POST /api/v1/reports/upload`)
3. Backend saves file and creates report record
4. ML module preprocesses image/PDF
5. Tesseract extracts text and medical values
6. HealthAnalyzer assesses health condition
7. Results stored in database
8. Frontend receives report with analysis
9. Dashboard displays results

### Dashboard Display Flow
1. User navigates to Dashboard
2. Frontend fetches reports (`GET /api/v1/reports/user/{user_id}`)
3. Frontend fetches analysis for latest report
4. Components render with data:
   - HealthStatus shows overall condition
   - MetricCards display individual metrics
   - Charts visualize distributions and trends
   - RecommendationCards show health tips

## Database Schema

### Users Table
- id (PK)
- email (unique)
- username (unique)
- full_name
- hashed_password
- is_active
- is_admin
- created_at
- updated_at

### Medical Reports Table
- id (PK)
- user_id (FK) → Users
- file_name
- file_path
- file_type
- file_size
- status
- extracted_text
- health_condition
- health_category
- confidence_score
- analysis_summary
- key_metrics (JSON)
- test_results (JSON)
- recommendations (JSON)
- created_at
- updated_at

### Analyses Table
- id (PK)
- report_id (FK, unique) → MedicalReports
- statistical_summary (JSON)
- data_distribution (JSON)
- anomalies (JSON)
- vital_signs (JSON)
- organ_assessment (JSON)
- risk_factors (JSON)
- model_predictions (JSON)
- model_confidence
- model_version
- clinical_notes
- follow_up_required (JSON)
- created_at
- updated_at

## API Response Structure

### Report Upload Response
```json
{
  "id": 1,
  "user_id": 1,
  "file_name": "blood_test.pdf",
  "file_type": "pdf",
  "status": "completed",
  "health_condition": "normal",
  "health_category": "normal",
  "confidence_score": 95.5,
  "key_metrics": {...},
  "recommendations": [...],
  "created_at": "2024-02-25T10:00:00",
  "updated_at": "2024-02-25T10:05:00"
}
```

### Health Assessment Response
```json
{
  "condition": "normal",
  "category": "normal",
  "confidence": 95.5,
  "summary": "Overall health assessment",
  "key_findings": [...],
  "recommendations": [...]
}
```

## Environment Configuration

### Backend .env
```
ENVIRONMENT=development
DATABASE_URL=postgresql://user:password@localhost:5432/medical_report_db
SECRET_KEY=your-secret-key
SERVER_PORT=8000
MAX_UPLOAD_SIZE=52428800
```

### Frontend .env
```
VITE_API_URL=http://localhost:8000/api/v1
```

## Deployment Considerations

1. **Backend**
   - Use production WSGI server (Gunicorn)
   - Configure PostgreSQL properly
   - Set up environment variables securely
   - Enable HTTPS
   - Configure CORS properly

2. **Frontend**
   - Build optimized production bundle
   - Configure deployment domain in API URL
   - Set up CDN for static assets
   - Enable gzip compression

3. **Security**
   - Hash passwords with bcrypt
   - Implement JWT authentication
   - Use HTTPS everywhere
   - Validate all inputs
   - Implement rate limiting
   - Set up API keys for external services

## Development Workflow

1. Make changes in feature branch
2. Test locally
3. Format code (black, prettier)
4. Lint code (flake8, eslint)
5. Commit with clear messages
6. Push to repository
7. Create pull request
8. Code review
9. Merge to main
