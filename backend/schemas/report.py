"""
Medical Report Pydantic Schemas for API Request/Response
"""

from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime
from enum import Enum


class ReportStatus(str, Enum):
    """Report status enum"""
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


class HealthCategory(str, Enum):
    """Health category enum"""
    NORMAL = "normal"
    MILD = "mild"
    MODERATE = "moderate"
    SEVERE = "severe"
    CRITICAL = "critical"


class ReportUploadRequest(BaseModel):
    """Report upload request"""
    patient_name: Optional[str] = None
    patient_age: Optional[int] = None
    patient_gender: Optional[str] = None


class ReportBase(BaseModel):
    """Base report schema"""
    file_name: str
    file_type: str


class ReportCreate(ReportBase):
    """Report creation schema"""
    pass


class AnalysisResponse(BaseModel):
    """Analysis results schema"""
    id: int
    statistical_summary: Optional[Dict[str, Any]] = None
    data_distribution: Optional[Dict[str, Any]] = None
    anomalies: Optional[Dict[str, Any]] = None
    vital_signs: Optional[Dict[str, Any]] = None
    organ_assessment: Optional[Dict[str, Any]] = None
    risk_factors: Optional[Any] = None  # Can be dict or list
    model_predictions: Optional[Dict[str, Any]] = None
    model_confidence: Optional[float] = None
    clinical_notes: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class ReportResponse(ReportBase):
    """Report response schema"""
    id: int
    user_id: int
    file_path: str
    file_size: int
    status: ReportStatus
    extracted_text: Optional[str] = None
    health_condition: Optional[str] = None
    health_category: Optional[HealthCategory] = None
    confidence_score: Optional[float] = None
    analysis_summary: Optional[str] = None
    key_metrics: Optional[Dict[str, Any]] = None
    test_results: Optional[Dict[str, Any]] = None
    recommendations: Optional[List[str]] = None
    analysis: Optional[AnalysisResponse] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class ReportListResponse(BaseModel):
    """Report list response"""
    total: int
    reports: List[ReportResponse]


class HealthAssessmentResponse(BaseModel):
    """Health assessment response"""
    condition: str
    category: str
    confidence: float
    summary: str
    key_findings: List[str]
    recommendations: List[str]
