#!/usr/bin/env python3
"""
Direct test of the Medical Report Analyzer (no API)
"""

import sys
import os

# Add the current directory and backend to path
current_dir = os.path.dirname(os.path.abspath(__file__))
backend_dir = os.path.join(current_dir, 'backend')
sys.path.insert(0, backend_dir)
sys.path.insert(0, current_dir)

try:
    from ml.analyzer import HealthAnalyzer
except ImportError:
    from backend.ml.analyzer import HealthAnalyzer
from pathlib import Path

# Initialize analyzer
analyzer = HealthAnalyzer()

# Test reports
TEST_REPORTS = [
    ("report_normal.txt", "John Smith"),
    ("report_mild_concern.txt", "Sarah Johnson"),
    ("report_moderate.txt", "Robert Davis"),
    ("report_critical.txt", "Elizabeth Martinez"),
]

def test_analyzer():
    """Test the analyzer directly"""
    print("\n" + "="*70)
    print("🏥 DIRECT ANALYZER TEST (No API)")
    print("="*70)
    
    results = []
    
    for report_file, patient_name in TEST_REPORTS:
        report_path = Path(f"test_reports/{report_file}")
        
        if not report_path.exists():
            print(f"\n❌ Report not found: {report_path}")
            continue
        
        print(f"\n{'='*70}")
        print(f"📄 Testing: {report_file}")
        print(f"Patient: {patient_name}")
        print(f"{'='*70}")
        
        # Read text from file
        with open(report_path, 'r') as f:
            report_text = f.read()
        
        # Extract metrics
        print("\n1️⃣ Extracting medical metrics from report...")
        metrics = analyzer.extract_metrics_from_text(report_text)
        
        if metrics:
            print(f"   ✅ Found {len(metrics)} metrics:")
            for key, value in metrics.items():
                unit = analyzer._get_metric_unit(key)
                print(f"      • {key}: {value} {unit}")
        else:
            print("   ℹ️  No metrics extracted - would use fallback metrics")
        
        # Assess health condition
        print("\n2️⃣ Assessing health condition...")
        assessment = analyzer.assess_health_condition(metrics if metrics else {})
        
        print(f"   Category: {assessment['health_category'].upper()}")
        print(f"   Severity Score: {assessment['overall_severity_score']:.2f}/4.0")
        print(f"   Confidence: {assessment['confidence_score']:.1f}%")
        
        # Show flags if any
        flags = assessment.get('flags', [])
        if flags:
            print(f"\n   ⚠️  Flags Detected:")
            for flag in flags:
                print(f"      {flag}")
        
        # Show analysis
        print(f"\n   📋 Analysis: {assessment.get('detailed_analysis', 'No analysis')}")
        
        # Generate recommendations
        print("\n3️⃣ Generating health recommendations...")
        recommendations = analyzer.generate_recommendations(assessment)
        
        for rec in recommendations:
            print(f"   {rec}")
        
        # Store result
        results.append({
            'patient': patient_name,
            'category': assessment['health_category'],
            'score': assessment['overall_severity_score'],
            'confidence': assessment['confidence_score'],
        })
    
    # Summary
    if results:
        print(f"\n" + "="*70)
        print("📊 TEST SUMMARY")
        print(f"{'='*70}")
        print(f"\n{'Patient':<20} | {'Category':<20} | {'Severity':<10} | {'Confidence':<10}")
        print("-" * 70)
        
        for res in results:
            print(f"{res['patient']:<20} | {res['category']:<20} | {res['score']:>8.2f} | {res['confidence']:>8.1f}%")
        
        print(f"\n✅ Successfully analyzed {len(results)} reports!")

if __name__ == "__main__":
    test_analyzer()
