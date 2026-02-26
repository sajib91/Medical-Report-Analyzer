"""
Application Configuration Settings
"""

from pydantic_settings import BaseSettings
from typing import Optional, List


class Settings(BaseSettings):
    """Application settings"""
    
    # Project Info
    PROJECT_NAME: str = "Medical Report Analyzer"
    PROJECT_VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Environment
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    
    # Server Configuration
    SERVER_HOST: str = "0.0.0.0"
    SERVER_PORT: int = 8000
    SERVER_RELOAD: bool = True
    
    # Database Configuration
    DATABASE_URL: str = "sqlite:///./medical_report_analyzer.db"
    DATABASE_ECHO: bool = False
    
    # Security
    SECRET_KEY: str = "change-me-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # File Upload
    MAX_UPLOAD_SIZE: int = 52428800  # 50MB
    ALLOWED_EXTENSIONS: str = "txt,pdf,jpg,jpeg,png,dcm"
    UPLOAD_DIR: str = "./uploads"
    
    # ML Model Configuration
    MODEL_PATH: str = "./models/trained_models"
    TESSERACT_PATH: Optional[str] = None
    
    # CORS Configuration
    CORS_ORIGINS: str = "*"
    
    @property
    def allowed_extensions_list(self) -> List[str]:
        """Get allowed extensions as a list"""
        return [ext.strip() for ext in self.ALLOWED_EXTENSIONS.split(",")]
    
    @property
    def cors_origins_list(self) -> List[str]:
        """Get CORS origins as a list"""
        origins = self.CORS_ORIGINS.split(",")
        return [origin.strip() for origin in origins]
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# Global settings instance
settings = Settings()



# Global settings instance
settings = Settings()
