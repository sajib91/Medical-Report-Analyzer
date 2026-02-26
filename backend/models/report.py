"""
Medical Report Database Model
"""

from sqlalchemy import Column, Integer, String, Text, Float, ForeignKey, JSON, Enum
from sqlalchemy.orm import relationship
import enum
from models.base import Base, TimestampMixin


class ReportStatus(str, enum.Enum):
    """Report processing status"""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class HealthCategory(str, enum.Enum):
    """Health condition categories"""
    NORMAL = "normal"
    MILD = "mild"
    MODERATE = "moderate"
    SEVERE = "severe"
    CRITICAL = "critical"


class MedicalReport(Base, TimestampMixin):
    """Medical Report Model"""
    
    __tablename__ = "medical_reports"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # File Information
    file_name = Column(String, nullable=False)
    file_path = Column(String, nullable=False)
    file_type = Column(String, nullable=False)  # pdf, jpg, png, dcm
    file_size = Column(Integer, nullable=False)
    
    # Report Data
    status = Column(Enum(ReportStatus), default=ReportStatus.PENDING)
    extracted_text = Column(Text, nullable=True)
    
    # Analysis Results
    health_condition = Column(String, nullable=True)
    health_category = Column(Enum(HealthCategory), nullable=True)
    confidence_score = Column(Float, nullable=True)
    analysis_summary = Column(Text, nullable=True)
    
    # Statistical Analysis
    key_metrics = Column(JSON, nullable=True)  # e.g., {"glucose": 120, "blood_pressure": "120/80"}
    test_results = Column(JSON, nullable=True)
    recommendations = Column(JSON, nullable=True)  # List of health recommendations
    
    # Relationships
    user = relationship("User", back_populates="reports")
    analysis = relationship("Analysis", back_populates="report", uselist=False, cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<MedicalReport(id={self.id}, user_id={self.user_id}, status={self.status})>"
