#!/usr/bin/env python3
"""
Database initialization script for Flask Image Processing App
Simple approach using db.create_all() instead of migrations
"""

from app import create_app, db
from app.models import Image

def init_database():
    """Initialize database with all tables"""
    app = create_app()

    with app.app_context():
        print("Creating database tables...")
        db.create_all()
        print("[SUCCESS] Database initialized successfully!")

        # Verify tables were created
        print("\nDatabase tables:")
        print(f"- Images table: {Image.__tablename__}")

        # Test database connection
        try:
            # Count existing images
            image_count = Image.query.count()
            print(f"\n[INFO] Current images in database: {image_count}")
            print("[SUCCESS] Database connection verified!")
        except Exception as e:
            print(f"[ERROR] Database connection error: {e}")
            return False

        return True

if __name__ == '__main__':
    print("Initializing Flask Image Processing Database...")
    print("=" * 50)

    success = init_database()

    if success:
        print("\n[SUCCESS] Database setup completed!")
        print("You can now run the application with: python run.py")
    else:
        print("\n[ERROR] Database setup failed!")
        print("Please check the error messages above.")