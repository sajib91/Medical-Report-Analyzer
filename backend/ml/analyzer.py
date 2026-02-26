"""
Medical Report Analyzer Module
Performs AI-driven statistical analysis and health assessment
"""

import numpy as np
from typing import Dict, List, Tuple, Any, Optional
from sklearn.preprocessing import StandardScaler
from datetime import datetime
import re


class HealthAnalyzer:
    """Analyze medical data and assess health condition using AI-driven metrics"""
    
    # Comprehensive health thresholds based on clinical guidelines
    THRESHOLDS = {
        'blood_pressure_systolic': {'normal': (90, 120), 'elevated': (120, 140), 'high': (140, 300)},
        'blood_pressure_diastolic': {'normal': (60, 80), 'elevated': (80, 90), 'high': (90, 200)},
        'glucose': {'low': (0, 70), 'normal': (70, 100), 'prediabetic': (100, 126), 'diabetic': (126, 500)},
        'hemoglobin': {'low': (0, 12), 'normal': (12, 17.5), 'high': (17.5, 50)},
        'hematocrit': {'low': (0, 35), 'normal': (35, 50), 'high': (50, 100)},
        'cholesterol': {'optimal': (0, 200), 'borderline': (200, 240), 'high': (240, 500)},
        'ldl': {'optimal': (0, 100), 'borderline': (100, 160), 'high': (160, 500)},
        'hdl': {'low': (0, 40), 'normal': (40, 60), 'high': (60, 500)},
        'triglycerides': {'normal': (0, 150), 'borderline': (150, 200), 'high': (200, 500)},
        'heart_rate': {'low': (0, 60), 'normal': (60, 100), 'high': (100, 200)},
        'temperature': {'hypothermia': (0, 36.1), 'normal': (36.1, 37.3), 'fever': (37.3, 43)},
        'bmi': {'underweight': (0, 18.5), 'normal': (18.5, 25), 'overweight': (25, 30), 'obese': (30, 100)},
        'creatinine': {'low': (0, 0.6), 'normal': (0.6, 1.2), 'high': (1.2, 10)},
        'sodium': {'low': (0, 135), 'normal': (135, 145), 'high': (145, 200)},
        'potassium': {'low': (0, 3.5), 'normal': (3.5, 5.0), 'high': (5.0, 10)},
    }
    
    # Risk factors and their weights
    RISK_FACTORS = {
        'smoking': 0.3,
        'diabetes': 0.25,
        'hypertension': 0.25,
        'family_history': 0.2,
        'sedentary_lifestyle': 0.15,
        'obesity': 0.2,
        'age_over_50': 0.15,
    }
    
    def __init__(self):
        """Initialize analyzer"""
        self.scaler = StandardScaler()
    
    def extract_metrics_from_text(self, text: str) -> Dict[str, Any]:
        """
        Extract medical metrics from medical report text
        
        Args:
            text: Raw medical report text
            
        Returns:
            Dictionary of extracted metrics
        """
        metrics = {}
        
        # Extract blood pressure
        bp_pattern = r'(?:blood pressure|BP|bp)\s*[:=]?\s*(\d{2,3})\s*[/\\]\s*(\d{2,3})'
        bp_match = re.search(bp_pattern, text, re.IGNORECASE)
        if bp_match:
            metrics['blood_pressure_systolic'] = float(bp_match.group(1))
            metrics['blood_pressure_diastolic'] = float(bp_match.group(2))
        
        # Extract glucose level
        glucose_pattern = r'(?:glucose|blood sugar|fasting glucose)\s*[:=]?\s*(\d{2,3})'
        glucose_match = re.search(glucose_pattern, text, re.IGNORECASE)
        if glucose_match:
            metrics['glucose'] = float(glucose_match.group(1))
        
        # Extract cholesterol levels
        cholesterol_patterns = {
            'cholesterol': r'(?:total\s+)?cholesterol\s*[:=]?\s*(\d{2,3})',
            'ldl': r'(?:ldl|bad\s+cholesterol)\s*[:=]?\s*(\d{2,3})',
            'hdl': r'(?:hdl|good\s+cholesterol)\s*[:=]?\s*(\d{2,3})',
            'triglycerides': r'(?:triglycerides|trigs)\s*[:=]?\s*(\d{2,3})',
        }
        for metric_name, pattern in cholesterol_patterns.items():
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                metrics[metric_name] = float(match.group(1))
        
        # Extract hemoglobin
        hgb_pattern = r'(?:hemoglobin|hgb|hb)\s*[:=]?\s*([\d.]+)'
        hgb_match = re.search(hgb_pattern, text, re.IGNORECASE)
        if hgb_match:
            metrics['hemoglobin'] = float(hgb_match.group(1))
        
        # Extract heart rate
        hr_pattern = r'(?:heart rate|hr|pulse)\s*[:=]?\s*(\d{2,3})'
        hr_match = re.search(hr_pattern, text, re.IGNORECASE)
        if hr_match:
            metrics['heart_rate'] = float(hr_match.group(1))
        
        # Extract temperature
        temp_pattern = r'(?:temperature|temp)\s*[:=]?\s*([\d.]+)'
        temp_match = re.search(temp_pattern, text, re.IGNORECASE)
        if temp_match:
            metrics['temperature'] = float(temp_match.group(1))
        
        # Extract creatinine
        creat_pattern = r'(?:creatinine|creat)\s*[:=]?\s*([\d.]+)'
        creat_match = re.search(creat_pattern, text, re.IGNORECASE)
        if creat_match:
            metrics['creatinine'] = float(creat_match.group(1))
        
        # Extract sodium and potassium
        electrolyte_patterns = {
            'sodium': r'(?:sodium|na)\s*[:=]?\s*(\d{2,3})',
            'potassium': r'(?:potassium|k)\s*[:=]?\s*([\d.]+)',
        }
        for metric_name, pattern in electrolyte_patterns.items():
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                metrics[metric_name] = float(match.group(1))

        # Extract BMI
        bmi_pattern = r'\bBMI\b\s*[:=]?\s*([\d.]+)'
        bmi_match = re.search(bmi_pattern, text, re.IGNORECASE)
        if bmi_match:
            try:
                metrics['bmi'] = float(bmi_match.group(1))
            except ValueError:
                pass

        # Extract hematocrit if present
        hct_pattern = r'(?:hematocrit|hct)\s*[:=]?\s*([\d.]+)'
        hct_match = re.search(hct_pattern, text, re.IGNORECASE)
        if hct_match:
            metrics['hematocrit'] = float(hct_match.group(1))

        # Extract simple demographic info if available
        age_pattern = r'age\s*[:=]?\s*(\d{1,3})'
        age_match = re.search(age_pattern, text, re.IGNORECASE)
        if age_match:
            metrics['age'] = int(age_match.group(1))
        
        return metrics

    def extract_risk_factors_from_text(self, text: str) -> Dict[str, bool]:
        """
        Heuristically extract binary risk-factors from free text (smoking, diabetes, hypertension etc.)
        Returns a dict of booleans keyed by known risk factor names.
        """
        text_l = text.lower() if text else ""
        return {
            'smoking': bool(re.search(r'\b(smoker|smoking|tobacco)\b', text_l)),
            'diabetes': bool(re.search(r'\b(diabetes|diabetic|hba1c)\b', text_l)),
            'hypertension': bool(re.search(r'\b(hypertens|blood pressure|hypertension)\b', text_l)),
            'family_history': bool(re.search(r'\bfamily history\b', text_l)),
            'sedentary_lifestyle': bool(re.search(r'\b(sedentary|inactive|no exercise)\b', text_l)),
            'obesity': bool(re.search(r'\b(obesity|obese)\b', text_l)),
            'age_over_50': bool(re.search(r'age\s*[:=]?\s*(5[0-9]|6[0-9]|7[0-9]|8[0-9]|9[0-9])', text_l)),
        }
    
    def assess_health_condition(self, metrics: Dict[str, Any], risk_factors: Optional[Dict[str, bool]] = None) -> Dict[str, Any]:
        """
        Assess overall health condition based on metrics using AI-driven analysis
        
        Args:
            metrics: Dictionary of medical metrics
            risk_factors: Dictionary of risk factors (smoking, diabetes, etc.)
            
        Returns:
            Comprehensive health assessment results
        """
        if not metrics:
            return {
                'metric_assessments': {},
                'overall_severity_score': 0,
                'health_category': 'insufficient_data',
                'confidence_score': 0,
                'detailed_analysis': 'Insufficient data for analysis',
                'recommendations': ['Please provide medical metrics for analysis'],
            }
        
        assessments = {}
        severity_scores = []
        flags = []
        
        # Assess each metric
        for metric, value in metrics.items():
            if value is not None:
                assessment = self._assess_single_metric(metric, value)
                assessments[metric] = assessment
                severity_scores.append(assessment['severity_score'])
                
                # Flag critical issues
                if assessment['severity_score'] >= 3:
                    flags.append(f"🚨 {metric}: {assessment['status'].upper()} ({value})")
                elif assessment['severity_score'] >= 2:
                    flags.append(f"⚠️ {metric}: {assessment['status']} ({value})")
        
        # Calculate overall health category
        avg_severity = float(np.mean(severity_scores)) if severity_scores else 0.0

        # Apply risk factors (increase severity modestly)
        risk_score = self._calculate_risk_score(risk_factors or {})
        adjusted_severity = avg_severity + (risk_score * 0.6)

        # Consider maximum severity and critical counts to avoid averaging down serious findings
        max_severity = float(np.max(severity_scores)) if severity_scores else 0.0
        critical_count = len([s for s in severity_scores if s >= 3.0])

        # Boost adjusted severity if any critical findings or many abnormal metrics
        if critical_count >= 1:
            # Ensure adjusted severity reflects at least the max severity and push towards critical
            adjusted_severity = max(adjusted_severity, max_severity + 0.5)
        else:
            abnormal_count = len([s for s in severity_scores if s >= 2.0])
            if abnormal_count >= max(2, len(severity_scores) // 3):
                adjusted_severity = max(adjusted_severity, avg_severity + 0.7)

        # Cap within expected range
        adjusted_severity = float(min(4.0, max(0.0, adjusted_severity)))
        
        # Generate detailed analysis
        detailed_analysis = self._generate_detailed_analysis(assessments, flags)

        # Compute confidence based on the assessed data (more reliable than raw counts)
        confidence = float(self._calculate_confidence(assessments))

        return {
            'metric_assessments': assessments,
            'overall_severity_score': float(adjusted_severity),
            'health_category': self._severity_to_category(adjusted_severity),
            'confidence_score': confidence,
            'flags': flags,
            'detailed_analysis': detailed_analysis,
            'risk_score': float(risk_score * 100),
        }
    
    def _assess_single_metric(self, metric: str, value: float) -> Dict[str, Any]:
        """Assess a single medical metric with detailed status"""
        severity_score = 0.0
        status = "unknown"
        normal_range = None
        
        # Handle different metric types
        if metric in self.THRESHOLDS:
            thresholds = self.THRESHOLDS[metric]
            
            # Find applicable threshold range
            for status_name, (low, high) in thresholds.items():
                if low <= value <= high:
                    status = status_name
                    normal_range = (low, high)
                    break
            
            # Assign a more granular severity score (0-4)
            if status in ['normal', 'optimal']:
                severity_score = 0.0
            elif status in ['elevated', 'borderline', 'mild', 'prediabetic']:
                severity_score = 1.0
            elif status in ['high', 'overweight']:
                severity_score = 2.0
            elif status in ['obese', 'diabetic']:
                severity_score = 3.0
            elif status in ['critical']:
                severity_score = 4.0
        
        return {
            'value': float(value),
            'status': status,
            'severity_score': float(severity_score),
            'normal_range': normal_range,
            'unit': self._get_metric_unit(metric),
            'timestamp': datetime.utcnow().isoformat(),
        }
    
    def _severity_to_category(self, score: float) -> str:
        """Convert severity score to health category"""
        # Map numeric score (0-4) to discrete categories
        if score < 0.75:
            return "normal"
        elif score < 1.75:
            return "mild"
        elif score < 2.75:
            return "moderate"
        elif score < 3.75:
            return "severe"
        else:
            return "critical"
    
    def _calculate_risk_score(self, risk_factors: Dict[str, bool]) -> float:
        """Calculate overall risk score from risk factors"""
        score = 0.0
        for factor, present in risk_factors.items():
            if present and factor in self.RISK_FACTORS:
                score += self.RISK_FACTORS[factor]
        return min(1.0, score)
    
    def _calculate_confidence(self, metrics: Dict[str, Any]) -> float:
        """Calculate confidence score based on data completeness and quality"""
        # Completeness component
        total_expected = len(self.THRESHOLDS)
        provided = len([v for v in metrics.values() if v is not None])
        completeness = provided / max(total_expected, 1)

        # Severity-informed component: compute an inverse severity factor
        assessed = [m.get('severity_score', 0) for m in metrics.values() if isinstance(m, dict)]
        # If metrics passed are raw numbers, fallback to light confidence based on completeness
        if assessed:
            avg_sev = float(np.mean(assessed)) / 4.0 if assessed else 0.0
            severity_factor = max(0.0, 1.0 - avg_sev)
        else:
            severity_factor = 1.0

        # Combine components, penalize if completeness is low
        confidence = (0.6 * completeness + 0.4 * severity_factor)
        confidence = max(0.0, min(1.0, confidence)) * 100
        return float(confidence)
    
    def _get_metric_unit(self, metric: str) -> str:
        """Get unit of measurement for metric"""
        units = {
            'blood_pressure_systolic': 'mmHg',
            'blood_pressure_diastolic': 'mmHg',
            'glucose': 'mg/dL',
            'hemoglobin': 'g/dL',
            'hematocrit': '%',
            'cholesterol': 'mg/dL',
            'ldl': 'mg/dL',
            'hdl': 'mg/dL',
            'triglycerides': 'mg/dL',
            'heart_rate': 'bpm',
            'temperature': '°C',
            'bmi': 'kg/m²',
            'creatinine': 'mg/dL',
            'sodium': 'mEq/L',
            'potassium': 'mEq/L',
        }
        return units.get(metric, 'units')
    
    def _generate_detailed_analysis(self, assessments: Dict[str, Any], flags: List[str]) -> str:
        """Generate detailed health analysis narrative"""
        if not assessments:
            return "No medical data available for analysis."
        
        # Count health statuses
        healthy_count = sum(1 for a in assessments.values() if a['status'] in ['normal', 'optimal'])
        concern_count = sum(1 for a in assessments.values() if a['status'] in ['elevated', 'borderline'])
        abnormal_count = sum(1 for a in assessments.values() if a['status'] in ['high', 'low', 'critical', 'diabetic'])
        
        total = len(assessments)
        
        # Generate narrative
        narrative = f"Analysis of {total} medical metrics: "
        narrative += f"{healthy_count} normal, {concern_count} with caution, {abnormal_count} abnormal. "
        
        if abnormal_count > 0:
            narrative += f"⚠️ {abnormal_count} abnormal result(s) detected requiring medical attention. "
        if concern_count > 0:
            narrative += f"📊 {concern_count} metric(s) in cautionary range. "
        
        if not flags:
            narrative += "Overall health status is stable."
        
        return narrative
    
    def statistical_analysis(self, data: List[float]) -> Dict[str, Any]:
        """
        Perform statistical analysis on numerical data
        
        Args:
            data: List of numerical values
            
        Returns:
            Statistical summary
        """
        if not data:
            return {}
        
        data_array = np.array(data)
        
        return {
            'mean': float(np.mean(data_array)),
            'median': float(np.median(data_array)),
            'std_dev': float(np.std(data_array)),
            'min': float(np.min(data_array)),
            'max': float(np.max(data_array)),
            'quartiles': {
                'q1': float(np.percentile(data_array, 25)),
                'q2': float(np.percentile(data_array, 50)),
                'q3': float(np.percentile(data_array, 75)),
            },
            'skewness': float(np.mean((data_array - np.mean(data_array)) ** 3) / (np.std(data_array) ** 3)) if np.std(data_array) > 0 else 0,
        }
    
    def generate_recommendations(self, health_assessment: Dict[str, Any]) -> List[str]:
        """
        Generate health recommendations based on assessment
        
        Args:
            health_assessment: Health assessment results
            
        Returns:
            List of recommendations
        """
        recommendations = []
        category = health_assessment.get('health_category', 'normal')
        metrics = health_assessment.get('metric_assessments', {})
        
        # General recommendations based on category
        if category == 'critical':
            recommendations.append("🚨 URGENT: Seek immediate medical attention at emergency services")
        elif category == 'severe':
            recommendations.append("⚠️ Schedule urgent appointment with your doctor today")
        elif category == 'moderate':
            recommendations.append("📋 Consult with your healthcare provider within this week")
        elif category == 'mild':
            recommendations.append("💡 Monitor your health metrics regularly and schedule checkup")
        else:
            recommendations.append("✅ Maintain current healthy lifestyle")
        
        # Specific metric recommendations
        for metric, assessment in metrics.items():
            status = assessment.get('status', '')
            value = assessment.get('value', 0)
            
            # Glucose management
            if 'glucose' in metric:
                if 'high' in status or 'diabetic' in status:
                    recommendations.append("🍎 Reduce sugar intake, increase exercise, monitor glucose regularly")
                elif 'prediabetic' in status:
                    recommendations.append("⚠️ Pre-diabetic levels detected - adjust diet and increase exercise")
            
            # Cholesterol management
            if 'cholesterol' in metric or 'ldl' in metric:
                if 'high' in status:
                    recommendations.append("🥗 Reduce saturated fats, increase fiber intake, consider medication review")
            
            if 'hdl' in metric and 'low' in status:
                recommendations.append("🏃 Increase aerobic exercise to raise good cholesterol")
            
            if 'triglycerides' in metric and ('high' in status or 'borderline' in status):
                recommendations.append("🚫 Reduce alcohol intake and refined carbohydrates")
            
            # Blood pressure management
            if 'blood_pressure' in metric and 'high' in status:
                recommendations.append("🧂 Reduce sodium intake, increase potassium, practice stress management")
            
            # Heart rate
            if 'heart_rate' in metric and 'high' in status:
                recommendations.append("😌 Practice relaxation techniques, reduce caffeine, increase rest")
            
            # Temperature
            if 'temperature' in metric and 'fever' in status:
                recommendations.append("🌡️ Monitor fever, stay hydrated, consult doctor if persists")
            
            # Kidney function
            if 'creatinine' in metric and 'high' in status:
                recommendations.append("💧 Increase water intake, reduce salt, consult nephrologist")
            
            # Blood count
            if 'hemoglobin' in metric and 'low' in status:
                recommendations.append("🥩 Increase iron-rich foods (red meat, spinach, beans)")
            
            if 'hemoglobin' in metric and 'high' in status:
                recommendations.append("🩸 Reduce iron intake, increase fluid intake")
        
        return recommendations
