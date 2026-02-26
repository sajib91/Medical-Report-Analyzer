#!/usr/bin/env python3
"""
Upload test reports via the API and show results.
Run with: cd backend && PYTHONPATH=. ./venv/bin/python scripts/upload_test_reports.py
"""
import requests
import json
from pathlib import Path

API_BASE = "http://localhost:8000/api/v1"
UPLOADS_DIR = Path("uploads/user_1")

test_files = [
    "normal_report.txt",
    "mild_condition_report.txt",
    "moderate_condition_report.txt",
    "severe_condition_report.txt",
]

print("="*70)
print("UPLOADING TEST MEDICAL REPORTS")
print("="*70)

for filename in test_files:
    filepath = UPLOADS_DIR / filename
    if not filepath.exists():
        print(f"❌ {filename}: File not found")
        continue

    with open(filepath, 'rb') as f:
        files = {'file': (filename, f, 'text/plain')}
        data = {
            'user_id': 1,
            'patient_name': filename.replace('_', ' ').replace('.txt', ''),
        }
        
        print(f"\n📤 Uploading: {filename}")
        try:
            response = requests.post(f"{API_BASE}/reports/upload", files=files, data=data, timeout=30)
            if response.status_code == 201:
                result = response.json()
                print(f"✅ Success (ID: {result['id']})")
                print(f"   Health Category: {result.get('health_category', 'N/A')}")
                print(f"   Status: {result.get('status', 'N/A')}")
                print(f"   Summary: {result.get('analysis_summary', 'N/A')[:80]}...")
            else:
                print(f"❌ Failed ({response.status_code})")
                print(f"   Error: {response.text[:200]}")
        except Exception as e:
            print(f"❌ Error: {str(e)}")

print("\n" + "="*70)
print("Fetch all user reports:")
print("="*70)
try:
    response = requests.get(f"{API_BASE}/reports/user/1?limit=10", timeout=30)
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Total Reports: {data['total']}")
        for r in data['reports'][:3]:
            print(f"\n📋 {r['file_name']}")
            print(f"   ID: {r['id']}")
            print(f"   Category: {r.get('health_category', 'N/A')}")
            print(f"   Confidence: {r.get('confidence_score', 'N/A'):.1f}%")
            print(f"   Summary: {r.get('analysis_summary', '')[:70]}...")
    else:
        print(f"❌ Failed ({response.status_code})")
except Exception as e:
    print(f"❌ Error: {str(e)}")

print("\n" + "="*70)
