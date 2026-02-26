"""
Analysis Results Database Model
"""

from sqlalchemy import Column, Integer, ForeignKey, JSON, Float, Text
from sqlalchemy.orm import relationship
from models.base import Base, TimestampMixin


class Analysis(Base, TimestampMixin):
    """Detailed Analysis Results Model"""
    
    __tablename__ = "analyses"
    
    id = Column(Integer, primary_key=True, index=True)
    report_id = Column(Integer, ForeignKey("medical_reports.id"), unique=True, nullable=False)
    
    # Statistical Analysis
    statistical_summary = Column(JSON, nullable=True)  # Detailed statistical metrics
    data_distribution = Column(JSON, nullable=True)    # Distribution analysis for histograms
    anomalies = Column(JSON, nullable=True)            # Detected anomalies
    
    # Health Assessment
    vital_signs = Column(JSON, nullable=True)
    organ_assessment = Column(JSON, nullable=True)
    risk_factors = Column(JSON, nullable=True)
    
    # ML Model Predictions
    model_predictions = Column(JSON, nullable=True)
    model_confidence = Column(Float, nullable=True)
    model_version = Column(Integer, default=1)
    
    # Detailed Analysis Notes
    clinical_notes = Column(Text, nullable=True)
    follow_up_required = Column(JSON, nullable=True)
    
    # Relationships
    report = relationship("MedicalReport", back_populates="analysis")
    
    def __repr__(self):
        return f"<Analysis(id={self.id}, report_id={self.report_id})>"
