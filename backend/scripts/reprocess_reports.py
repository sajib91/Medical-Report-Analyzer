"""
Reprocess existing reports to update analysis using the current HealthAnalyzer logic.
Run with: backend/venv/bin/python scripts/reprocess_reports.py
"""
from core.database import SessionLocal
from ml.analyzer import HealthAnalyzer
from models.report import MedicalReport, ReportStatus
from models.analysis import Analysis
import json

analyzer = HealthAnalyzer()

def main():
    db = SessionLocal()
    try:
        reports = db.query(MedicalReport).all()
        print(f"Found {len(reports)} reports to reprocess")
        for r in reports:
            try:
                print(f"Reprocessing report id={r.id} file={r.file_name}")
                metrics = r.key_metrics or {}
                # If extracted_text available, also extract risk factors
                risk_factors = analyzer.extract_risk_factors_from_text(r.extracted_text or "")
                assessment = analyzer.assess_health_condition(metrics, risk_factors)

                # Update report fields
                r.health_condition = assessment.get('health_category')
                r.health_category = assessment.get('health_category').upper() if assessment.get('health_category') else None
                r.confidence_score = assessment.get('confidence_score')
                r.analysis_summary = assessment.get('detailed_analysis')
                r.recommendations = analyzer.generate_recommendations(assessment)

                # Update or create analysis record
                if r.analysis:
                    a = r.analysis
                    a.statistical_summary = assessment
                    a.vital_signs = metrics
                    a.risk_factors = risk_factors
                    a.model_confidence = assessment.get('confidence_score')
                else:
                    a = Analysis(
                        report_id=r.id,
                        statistical_summary=assessment,
                        vital_signs=metrics,
                        risk_factors=risk_factors,
                        model_confidence=assessment.get('confidence_score')
                    )
                    db.add(a)

                r.status = ReportStatus.COMPLETED
                db.add(r)
                db.commit()
                print(f"Updated report {r.id}: category={r.health_category} confidence={r.confidence_score}")
            except Exception as e:
                print(f"Failed to reprocess {r.id}: {e}")
                db.rollback()
    finally:
        db.close()

if __name__ == '__main__':
    main()
