#!/usr/bin/env python3
"""
MockMate Professional Setup Script
=================================
"""

import os
import sys

def main():
    print("🚀 MockMate Professional Setup")
    print("=" * 50)
    
    try:
        # Initialize database first
        print("📊 Initializing database...")
        from app import init_database, populate_companies_and_roles
        init_database()
        populate_companies_and_roles()
        
        # Populate questions
        print("📝 Populating questions...")
        from populate_questions_pro import populate_questions
        populate_questions()
        
        print("\n✅ Setup completed successfully!")
        print("\n🎯 MockMate Professional is ready!")
        print("=" * 50)
        print("Features available:")
        print("• User authentication (login/register)")
        print("• 10 companies with specific job roles")
        print("• Company/role/difficulty specific questions")
        print("• Professional interview interface")
        print("• Detailed performance reports")
        print("• Interview history tracking")
        print("\nTo start the system:")
        print("python app.py")
        print("\nThen open: http://localhost:5000")
        
    except Exception as e:
        print(f"❌ Setup failed: {e}")
        print("Make sure MySQL is running and credentials are correct")
        sys.exit(1)

if __name__ == "__main__":
    main()