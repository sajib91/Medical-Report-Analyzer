#!/usr/bin/env python3
"""
Test script to upload sample medical reports and analyze them
"""

import requests
import json
from pathlib import Path

# API endpoint
API_BASE_URL = "http://localhost:8000/api/v1"
UPLOAD_ENDPOINT = f"{API_BASE_URL}/reports/upload"
ASSESSMENT_ENDPOINT = f"{API_BASE_URL}/reports/{{}}/analysis"

# Sample reports to test
TEST_REPORTS = [
    ("report_normal.txt", "John Smith", 35, "male"),
    ("report_mild_concern.txt", "Sarah Johnson", 42, "female"),
    ("report_moderate.txt", "Robert Davis", 58, "male"),
    ("report_critical.txt", "Elizabeth Martinez", 67, "female"),
]

def test_report_upload(report_file, patient_name, patient_age, patient_gender):
    """Upload and analyze a medical report"""
    
    report_path = Path(f"test_reports/{report_file}")
    
    if not report_path.exists():
        print(f"❌ Report file not found: {report_path}")
        return None
    
    # Read file content
    with open(report_path, 'r') as f:
        file_content = f.read()
    
    # Prepare form data
    files = {
        'file': (report_file, file_content.encode(), 'text/plain')
    }
    
    data = {
        'user_id': 1,
        'patient_name': patient_name,
        'patient_age': patient_age,
        'patient_gender': patient_gender,
    }
    
    print(f"\n{'='*70}")
    print(f"📄 Testing: {report_file}")
    print(f"Patient: {patient_name}, Age: {patient_age}, Gender: {patient_gender}")
    print(f"{'='*70}")
    
    try:
        # Upload report
        response = requests.post(UPLOAD_ENDPOINT, files=files, data=data, timeout=30)
        
        if response.status_code != 201:
            print(f"❌ Upload failed: {response.status_code}")
            print(f"Response: {response.text}")
            return None
        
        report_data = response.json()
        report_id = report_data.get('id')
        
        print(f"✅ Report uploaded successfully (ID: {report_id})")
        print(f"\n📊 ANALYSIS RESULTS:")
        print(f"   Health Category: {report_data.get('health_category', 'N/A')}")
        print(f"   Confidence Score: {report_data.get('confidence_score', 0):.1f}%")
        
        # Get detailed assessment
        assessment_url = ASSESSMENT_ENDPOINT.format(report_id)
        assessment = requests.get(assessment_url, timeout=10).json()
        
        print(f"\n🏥 DETAILED ASSESSMENT:")
        print(f"   Condition: {assessment.get('condition', 'N/A')}")
        print(f"   Category: {assessment.get('category', 'N/A')}")
        print(f"   Confidence: {assessment.get('confidence', 0):.1f}%")
        
        print(f"\n📝 KEY FINDINGS:")
        findings = assessment.get('key_findings', [])
        if findings:
            for finding in findings:
                print(f"   • {finding}")
        else:
            print("   • No abnormal findings")
        
        print(f"\n💡 RECOMMENDATIONS:")
        recommendations = assessment.get('recommendations', [])
        if recommendations:
            for rec in recommendations:
                print(f"   {rec}")
        else:
            print("   • Maintain current health status")
        
        print(f"\n📋 Summary: {assessment.get('summary', 'N/A')}")
        
        return {
            'report_id': report_id,
            'category': report_data.get('health_category'),
            'confidence': report_data.get('confidence_score'),
            'recommendations': recommendations
        }
        
    except requests.exceptions.ConnectionError:
        print("❌ Connection failed. Is the backend server running on port 8000?")
        return None
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return None

def main():
    """Run all tests"""
    print("\n" + "="*70)
    print("🏥 MEDICAL REPORT ANALYZER - TEST SUITE")
    print("="*70)
    print("\nTesting with 4 sample medical reports:")
    print("  1. Normal healthy patient")
    print("  2. Mild concern (elevated BP, prediabetes)")
    print("  3. Moderate concern (multiple conditions)")
    print("  4. Critical condition (emergency)")
    
    results = []
    
    for report_file, name, age, gender in TEST_REPORTS:
        result = test_report_upload(report_file, name, age, gender)
        if result:
            results.append(result)
    
    # Summary
    if results:
        print(f"\n" + "="*70)
        print("📊 TEST SUMMARY")
        print(f"{'='*70}")
        
        categories = {}
        for res in results:
            cat = res['category']
            categories[cat] = categories.get(cat, 0) + 1
        
        print("\nHealth Category Distribution:")
        for cat, count in categories.items():
            print(f"  • {cat}: {count} report(s)")
        
        avg_confidence = sum(r['confidence'] for r in results) / len(results)
        print(f"\nAverage Confidence Score: {avg_confidence:.1f}%")
        print(f"Reports Analyzed: {len(results)}")
        
        print("\n✅ All tests completed!")
    else:
        print("\n❌ No tests completed successfully")

if __name__ == "__main__":
    main()
