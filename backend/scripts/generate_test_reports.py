"""
Generate medical report test files for testing the system.
Run with: cd backend && PYTHONPATH=. ./venv/bin/python scripts/generate_test_reports.py
"""
import os
from pathlib import Path

# Create uploads directory if needed
uploads_dir = Path("uploads/user_1")
uploads_dir.mkdir(parents=True, exist_ok=True)

# Medical report samples with varied health conditions

normal_report = """PATIENT MEDICAL REPORT
========================
Date: 2026-02-25
Patient Name: John Healthy
Age: 28 years
Gender: Male

VITAL SIGNS
----------
Blood Pressure: 118/75 mmHg
Heart Rate: 68 bpm
Temperature: 36.8°C

LABORATORY RESULTS
------------------
Complete Blood Count:
- Hemoglobin: 15.2 g/dL (NORMAL)
- Hematocrit: 45%

Metabolic Panel:
- Fasting Glucose: 92 mg/dL (NORMAL)
- Total Cholesterol: 180 mg/dL (OPTIMAL)
- LDL Cholesterol: 100 mg/dL (OPTIMAL)
- HDL Cholesterol: 55 mg/dL (NORMAL)
- Triglycerides: 110 mg/dL (NORMAL)

Renal Function:
- Creatinine: 0.9 mg/dL (NORMAL)
- Sodium: 140 mEq/L (NORMAL)
- Potassium: 4.1 mEq/L (NORMAL)

CLINICAL IMPRESSION
-------------------
NORMAL: All vital signs and laboratory values are within normal ranges.
Patient demonstrates excellent overall health. Continue routine preventive care.
No abnormalities detected. Follow-up in 12 months.

Physician: Dr. Sarah Mitchell
License: MD-12345
"""

mild_condition_report = """PATIENT MEDICAL REPORT
========================
Date: 2026-02-25
Patient Name: Jane Slightly
Age: 35 years
Gender: Female

VITAL SIGNS
----------
Blood Pressure: 132/82 mmHg
Heart Rate: 75 bpm
Temperature: 37.0°C

LABORATORY RESULTS
------------------
Complete Blood Count:
- Hemoglobin: 13.5 g/dL (LOW-NORMAL)
- Hematocrit: 40%

Metabolic Panel:
- Fasting Glucose: 108 mg/dL (ELEVATED)
- Total Cholesterol: 215 mg/dL (BORDERLINE HIGH)
- LDL Cholesterol: 135 mg/dL (BORDERLINE)
- HDL Cholesterol: 42 mg/dL (LOW)
- Triglycerides: 145 mg/dL (NORMAL)

Renal Function:
- Creatinine: 1.0 mg/dL (NORMAL)
- Sodium: 138 mEq/L (NORMAL)
- Potassium: 4.3 mEq/L (NORMAL)

CLINICAL IMPRESSION
-------------------
MILD CONCERN: Some elevated glucose levels and borderline cholesterol noted.
Blood pressure slightly elevated. Recommend lifestyle modifications including
increased exercise, dietary changes, and weight management. Schedule follow-up
in 3 months. No medication indicated at this time.

Physician: Dr. James Anderson
License: MD-45680
"""

moderate_condition_report = """PATIENT MEDICAL REPORT
========================
Date: 2026-02-25
Patient Name: Robert Moderate
Age: 52 years
Gender: Male

VITAL SIGNS
----------
Blood Pressure: 148/95 mmHg
Heart Rate: 88 bpm
Temperature: 37.2°C

LABORATORY RESULTS
------------------
Complete Blood Count:
- Hemoglobin: 12.5 g/dL (LOW)
- Hematocrit: 38%

Metabolic Panel:
- Fasting Glucose: 145 mg/dL (HIGH - PREDIABETIC)
- Total Cholesterol: 260 mg/dL (HIGH)
- LDL Cholesterol: 170 mg/dL (HIGH)
- HDL Cholesterol: 35 mg/dL (LOW)
- Triglycerides: 250 mg/dL (HIGH)

Renal Function:
- Creatinine: 1.2 mg/dL (NORMAL)
- Sodium: 136 mEq/L (LOW)
- Potassium: 5.1 mEq/L (NORMAL)

CLINICAL IMPRESSION
-------------------
MODERATE CONCERN: Stage 2 hypertension detected. Multiple risk factors present
including elevated glucose, dyslipidemia, and anemia. Patient at increased
cardiovascular risk. URGENT: Schedule physician consultation for medication
review and intensive lifestyle intervention. Repeat labs in 4 weeks.

Physician: Dr. Michael Chen
License: MD-78901
"""

severe_condition_report = """PATIENT MEDICAL REPORT
========================
Date: 2026-02-25
Patient Name: Elizabeth Critical
Age: 68 years
Gender: Female

VITAL SIGNS
----------
Blood Pressure: 165/105 mmHg
Heart Rate: 102 bpm
Temperature: 38.2°C

LABORATORY RESULTS
------------------
Complete Blood Count:
- Hemoglobin: 9.8 g/dL (SEVERELY LOW)
- Hematocrit: 30%

Metabolic Panel:
- Fasting Glucose: 285 mg/dL (SEVERELY HIGH - DIABETIC)
- Total Cholesterol: 310 mg/dL (VERY HIGH)
- LDL Cholesterol: 200 mg/dL (VERY HIGH)
- HDL Cholesterol: 28 mg/dL (VERY LOW)
- Triglycerides: 420 mg/dL (VERY HIGH)

Renal Function:
- Creatinine: 2.2 mg/dL (SIGNIFICANTLY ELEVATED)
- Sodium: 131 mEq/L (LOW)
- Potassium: 6.0 mEq/L (HIGH)

CLINICAL IMPRESSION
-------------------
SEVERE/CRITICAL: Multiple severe abnormalities. Stage 3 hypertension with severe
dyslipidemia, severe hyperglycemia suggesting uncontrolled diabetes, significant
anemia, and impaired renal function. IMMEDIATE ACTION REQUIRED: Patient at high
risk for cardiovascular events and end-organ complications. Urgent hospitalization
recommended. Intensive medical management and specialist consultation required.

Physician: Dr. Edward Morrison
License: MD-56789
"""

# Write test reports
reports = {
    "normal_report.txt": normal_report,
    "mild_condition_report.txt": mild_condition_report,
    "moderate_condition_report.txt": moderate_condition_report,
    "severe_condition_report.txt": severe_condition_report,
}

for filename, content in reports.items():
    filepath = uploads_dir / filename
    filepath.write_text(content)
    print(f"✅ Created: {filepath}")

print(f"\n✅ Generated {len(reports)} test reports in {uploads_dir}")
