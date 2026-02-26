# 🏥 Medical Report Analyzer - AI-Powered Health Analysis System

A comprehensive AI/ML-powered medical report analysis system that leverages machine learning to extract insights from patient medical reports, provide health assessments, and generate statistical analysis with beautiful visualizations.

## 🌟 Features

### Core Functionality
- 📄 **Multi-format Report Upload** - Support for PDF, JPG, PNG, and DICOM medical reports
- 🤖 **AI-Powered Analysis** - Advanced ML algorithms to analyze medical data
- 📊 **Statistical Analysis** - Comprehensive statistical summaries and distributions
- 📈 **Data Visualization** - Interactive histograms, trends, and pie charts
- 🏥 **Health Assessment** - Categorized health conditions (Normal, Mild, Moderate, Severe, Critical)
- 💡 **Personalized Recommendations** - AI-generated health recommendations
- 📱 **Responsive UI** - Beautiful, mobile-friendly interface

### Technical Highlights
- **Backend**: FastAPI with Python ML libraries (TensorFlow, Scikit-learn, OpenCV)
- **Frontend**: Modern React with Tailwind CSS and Framer Motion animations
- **OCR**: Tesseract for text extraction from medical reports
- **Database**: PostgreSQL with SQLAlchemy ORM
- **API**: RESTful API with comprehensive documentation

## 📋 Project Structure

```
medical-report-analyzer/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 # FastAPI application
│   │   └── api/
│   │       └── v1/
│   │           ├── endpoints/       # API endpoints
│   │           │   ├── health.py
│   │           │   ├── reports.py
│   │           │   └── users.py
│   │           └── router.py
│   ├── core/
│   │   ├── config.py               # Application settings
│   │   └── database.py             # Database configuration
│   ├── models/
│   │   ├── base.py                 # Base model & mixins
│   │   ├── user.py                 # User model
│   │   ├── report.py               # Medical report model
│   │   ├── analysis.py             # Analysis results model
│   │   └── __init__.py
│   ├── ml/
│   │   ├── preprocessor.py         # OCR & text extraction
│   │   ├── analyzer.py             # Health analysis engine
│   │   └── __init__.py
│   ├── schemas/
│   │   ├── user.py                 # Pydantic schemas
│   │   └── report.py
│   ├── utils/
│   │   ├── file_handler.py         # File management
│   │   └── __init__.py
│   ├── .env                        # Environment variables
│   ├── requirements.txt            # Python dependencies
│   └── README.md
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── Cards.jsx           # Health metric cards
│   │   │   ├── Charts.jsx          # Data visualization
│   │   │   ├── FormElements.jsx    # Forms & upload
│   │   │   ├── Layout.jsx          # Navbar & footer
│   │   │   └── index.js
│   │   ├── pages/
│   │   │   ├── Home.jsx            # Landing page
│   │   │   ├── Upload.jsx          # Report upload
│   │   │   ├── Dashboard.jsx       # Analysis dashboard
│   │   │   └── Reports.jsx         # Report history
│   │   ├── services/
│   │   │   └── api.js              # API integration
│   │   ├── store.js                # State management
│   │   ├── App.jsx                 # Main component
│   │   ├── main.jsx                # Entry point
│   │   └── index.css               # Global styles
│   ├── public/                     # Static assets
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   ├── .env.example
│   ├── .gitignore
│   └── README.md
│
└── README.md (this file)
```

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 16+
- PostgreSQL 12+
- Tesseract OCR
- Git

### Backend Setup

1. **Navigate to backend directory**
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

5. **Setup PostgreSQL database**
   ```bash
   createdb medical_report_db
   ```

6. **Configure environment**
   ```bash
   # Edit .env file with your settings
   nano .env
   ```

7. **Run the backend server**
   ```bash
   python -m uvicorn app.main:app --reload
   ```
   The API will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Create environment file**
   ```bash
   cp .env.example .env.local
   ```

4. **Start development server**
   ```bash
   npm run dev
   ```
   The app will open at `http://localhost:5173`

## 📚 API Documentation

Once the backend is running, access the interactive API documentation:

- **Swagger UI**: http://localhost:8000/api/v1/docs
- **ReDoc**: http://localhost:8000/api/v1/redoc

### Key Endpoints

#### Health Check
- `GET /api/v1/health/status` - Service status
- `GET /api/v1/health/ready` - Readiness probe

#### User Management
- `POST /api/v1/users/register` - Register new user
- `GET /api/v1/users/{user_id}` - Get user details
- `PUT /api/v1/users/{user_id}` - Update user
- `DELETE /api/v1/users/{user_id}` - Delete user

#### Medical Reports
- `POST /api/v1/reports/upload` - Upload and analyze report
- `GET /api/v1/reports/user/{user_id}` - Get user's reports
- `GET /api/v1/reports/{report_id}` - Get report details
- `GET /api/v1/reports/{report_id}/analysis` - Get health assessment
- `DELETE /api/v1/reports/{report_id}` - Delete report

## 🎨 UI/UX Design

### Design System
- **Color Palette**: Blue gradients with green/yellow/red status indicators
- **Typography**: Poppins (headings) and Inter (body text)
- **Spacing**: Consistent 4px-based grid
- **Components**: Reusable card-based design

### Key Pages

#### Home Page
- Hero section with call-to-action
- Feature highlights
- How it works section
- Technology showcase

#### Upload Page
- Drag-and-drop file upload
- Patient information form
- File validation
- Processing status indicator

#### Dashboard
- Health status overview
- Key metrics display
- Statistical analysis charts
- Health recommendations
- Trends visualization

#### Reports List
- Report history
- Status indicators
- Quick actions (view, delete)
- Search and filter

## 🔧 Technology Stack

### Backend
| Technology | Purpose |
|-----------|---------|
| FastAPI | Web framework |
| SQLAlchemy | ORM |
| PostgreSQL | Database |
| Pydantic | Data validation |
| Tesseract OCR | Text extraction |
| OpenCV | Image processing |
| NumPy/Pandas | Data analysis |
| Scikit-learn | ML algorithms |
| TensorFlow | Deep learning |
| Matplotlib/Plotly | Visualization |

### Frontend
| Technology | Purpose |
|-----------|---------|
| React 18 | UI framework |
| Vite | Build tool |
| Tailwind CSS | Styling |
| Framer Motion | Animations |
| Recharts | Charts |
| Axios | HTTP client |
| React Router | Navigation |
| Zustand | State management |
| React Hot Toast | Notifications |

## 📊 Data Analysis Features

### Extracted Metrics
- Blood Pressure
- Glucose Level
- Hemoglobin
- Cholesterol
- Heart Rate
- Temperature
- White Blood Cells
- Platelets
- Sodium/Potassium

### Statistical Analysis
- Mean, Median, Standard Deviation
- Min/Max values
- Quartiles (Q1, Q2, Q3)
- Skewness calculations
- Distribution analysis

### Health Assessment
- Normal (Score: 0-0.5)
- Mild (Score: 0.5-1.5)
- Moderate (Score: 1.5-2.5)
- Severe (Score: 2.5-3.5)
- Critical (Score: 3.5+)

## 🔒 Security Features

- ✅ Password hashing with bcrypt
- ✅ JWT token authentication
- ✅ CORS protection
- ✅ File type validation
- ✅ File size validation
- ✅ Database connection pooling
- ✅ Environment variable configuration
- ✅ SQL injection prevention (SQLAlchemy)

## 📈 Performance Optimization

### Backend
- Database query optimization
- Connection pooling
- Async request handling
- Efficient image processing
- Caching strategies

### Frontend
- Code splitting
- Lazy loading
- Image optimization
- CSS minification
- JavaScript bundling

## 🧪 Testing

### Backend Testing
```bash
cd backend
pytest
```

### Frontend Testing
```bash
cd frontend
npm test
```

## 🚢 Deployment

### Backend Deployment (Heroku)
```bash
git push heroku main
```

### Frontend Deployment (Vercel/Netlify)
```bash
npm run build
# Deploy dist/ folder
```

## 📝 Configuration

### Environment Variables (Backend)

Create `.env` file in backend directory:

```env
ENVIRONMENT=development
DATABASE_URL=postgresql://user:password@localhost:5432/medical_report_db
SECRET_KEY=your-secret-key-here
SERVER_PORT=8000
MAX_UPLOAD_SIZE=52428800
TESSERACT_PATH=/usr/local/bin/tesseract
```

### Environment Variables (Frontend)

Create `.env.local` file in frontend directory:

```env
VITE_API_URL=http://localhost:8000/api/v1
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

## 👥 Authors

- **AI Medical Team** - Initial development

## 🙋 Support

For support, email support@medireport.com or open an issue on GitHub.

## 🔗 Useful Links

- [Backend Documentation](./backend/README.md)
- [Frontend Documentation](./frontend/README.md)
- [API Documentation](http://localhost:8000/api/v1/docs)
- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [React Docs](https://react.dev/)

## 📌 Roadmap

- [ ] User authentication improvements
- [ ] Mobile app (React Native)
- [ ] Advanced ML models
- [ ] Multilingual support
- [ ] Report comparison features
- [ ] AI-powered chatbot
- [ ] Integration with healthcare systems
- [ ] HIPAA compliance
- [ ] Advanced security features
- [ ] Real-time collaboration

## 🎯 Future Enhancements

1. **Multi-language Support** - Support for multiple languages
2. **Advanced Analytics** - Deeper statistical analysis
3. **Predictive Models** - Predict health trends
4. **Integration APIs** - Connect with hospital systems
5. **Mobile Applications** - iOS and Android apps
6. **Real-time Updates** - WebSocket for live updates
7. **Advanced Visualization** - 3D models and AR
8. **Voice Analysis** - Process voice-based medical reports

---

**Made with ❤️ for better healthcare**
