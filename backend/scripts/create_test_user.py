"""
Create a default test user for demo purposes.
Run with: cd backend && PYTHONPATH=. ./venv/bin/python scripts/create_test_user.py
"""
from core.database import SessionLocal
from models.user import User

db = SessionLocal()
try:
    # Check if user already exists
    existing = db.query(User).filter(User.id == 1).first()
    if existing:
        print(f"✅ User already exists: {existing.username}")
    else:
        # Create test user (use a simple hashed password)
        user = User(
            id=1,
            email="demo@medicreport.com",
            username="demo_user",
            full_name="Demo User",
            hashed_password="$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5YmMxSUqt6uFm",  # bcrypt hash of 'secret'
            is_active=True
        )
        db.add(user)
        db.commit()
        print(f"✅ Created user: {user.username} (ID: {user.id})")
finally:
    db.close()
