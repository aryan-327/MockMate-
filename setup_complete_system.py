"""
Complete MockMate System Setup Script
This script initializes the database, populates questions, and verifies the setup
"""

import mysql.connector
import sys
import json
from datetime import datetime

# Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '@Aruna123',  # Update this if needed
    'database': 'mockmate_pro'
}

def test_mysql_connection():
    """Test MySQL connection and provide helpful error messages"""
    print("🔍 Testing MySQL connection...")
    try:
        # Try connecting without database first
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        conn.close()
        print("✅ MySQL connection successful!")
        return True
    except mysql.connector.Error as err:
        if err.errno == 2003:
            print("❌ Error: Cannot connect to MySQL server.")
            print("   Please ensure MySQL is running: 'net start MySQL' or check XAMPP/WAMP")
        elif err.errno == 1045:
            print("❌ Error: Access denied. Please check username/password in DB_CONFIG")
            print(f"   Current: user='{DB_CONFIG['user']}', password='{DB_CONFIG['password']}'")
        else:
            print(f"❌ MySQL Error: {err}")
        return False

def init_database():
    """Initialize database with proper schema"""
    print("\n📦 Initializing database...")
    try:
        # Create database
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}")
        print(f"✅ Database '{DB_CONFIG['database']}' created/verified")
        cursor.close()
        conn.close()
        
        # Connect to created database
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # Create tables
        tables = [
            """
            CREATE TABLE IF NOT EXISTS users (
                user_id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(50) UNIQUE NOT NULL,
                password_hash VARCHAR(255) NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                full_name VARCHAR(100) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS companies (
                company_id INT AUTO_INCREMENT PRIMARY KEY,
                company_name VARCHAR(100) NOT NULL,
                industry VARCHAR(100),
                description TEXT
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS job_roles (
                role_id INT AUTO_INCREMENT PRIMARY KEY,
                role_name VARCHAR(100) NOT NULL,
                description TEXT
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS questions (
                question_id INT AUTO_INCREMENT PRIMARY KEY,
                company_id INT NOT NULL,
                role_id INT NOT NULL,
                question_text TEXT NOT NULL,
                question_type ENUM('mcq', 'descriptive') NOT NULL,
                difficulty_level ENUM('easy', 'moderate', 'difficult') NOT NULL,
                options JSON NULL,
                correct_answer TEXT NULL,
                keywords JSON NULL,
                category_tags JSON NULL,
                usage_count INT NOT NULL DEFAULT 0,
                last_used_at TIMESTAMP NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (company_id) REFERENCES companies(company_id),
                FOREIGN KEY (role_id) REFERENCES job_roles(role_id)
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS interview_sessions (
                session_id VARCHAR(50) PRIMARY KEY,
                user_id INT NOT NULL,
                company_id INT NOT NULL,
                role_id INT NOT NULL,
                difficulty_level ENUM('easy', 'moderate', 'difficult') NOT NULL,
                start_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                end_time TIMESTAMP NULL,
                status ENUM('in_progress', 'completed', 'abandoned') DEFAULT 'in_progress',
                total_score DECIMAL(5,2) DEFAULT 0.00,
                FOREIGN KEY (user_id) REFERENCES users(user_id),
                FOREIGN KEY (company_id) REFERENCES companies(company_id),
                FOREIGN KEY (role_id) REFERENCES job_roles(role_id)
            )
            """,
            """
            CREATE TABLE IF NOT EXISTS user_responses (
                response_id INT AUTO_INCREMENT PRIMARY KEY,
                session_id VARCHAR(50) NOT NULL,
                question_id INT NOT NULL,
                round_number TINYINT NULL,
                question_topic VARCHAR(100) NULL,
                user_answer TEXT NOT NULL,
                is_correct BOOLEAN DEFAULT FALSE,
                score DECIMAL(5,2) DEFAULT 0.00,
                time_taken INT DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (session_id) REFERENCES interview_sessions(session_id),
                FOREIGN KEY (question_id) REFERENCES questions(question_id)
            )
            """
        ]
        
        for table_sql in tables:
            cursor.execute(table_sql)
        
        conn.commit()
        cursor.close()
        conn.close()
        print("✅ All tables created successfully")
        return True
        
    except Exception as e:
        print(f"❌ Database initialization error: {e}")
        return False

def populate_companies_and_roles():
    """Populate companies and job roles"""
    print("\n🏢 Populating companies and roles...")
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # Check if already populated
        cursor.execute("SELECT COUNT(*) FROM companies")
        if cursor.fetchone()[0] > 0:
            print("ℹ️  Companies and roles already populated")
            cursor.close()
            conn.close()
            return True
        
        # Insert companies
        companies = [
            ('Google', 'Technology', 'Search engine and cloud computing giant'),
            ('Microsoft', 'Technology', 'Software and cloud services company'),
            ('Meta', 'Technology', 'Social media and virtual reality company'),
            ('Amazon', 'E-commerce/Cloud', 'E-commerce and cloud computing leader'),
            ('Apple', 'Technology', 'Consumer electronics and software company'),
            ('Netflix', 'Entertainment', 'Streaming and entertainment platform'),
            ('Accenture', 'Consulting', 'Global professional services company'),
            ('Wipro', 'IT Services', 'Information technology services company'),
            ('TCS', 'IT Services', 'Tata Consultancy Services'),
            ('Infosys', 'IT Services', 'Indian multinational IT company')
        ]
        
        cursor.executemany(
            "INSERT INTO companies (company_name, industry, description) VALUES (%s, %s, %s)",
            companies
        )
        
        # Insert job roles
        roles = [
            ('Frontend Developer', 'Develops user interfaces and client-side applications'),
            ('Backend Developer', 'Develops server-side logic and databases'),
            ('Full Stack Developer', 'Works on both frontend and backend development'),
            ('QA Tester', 'Tests software for bugs and quality assurance'),
            ('Java Developer', 'Specializes in Java programming and applications'),
            ('Python Developer', 'Specializes in Python programming and applications'),
            ('UI/UX Designer', 'Designs user interfaces and user experiences'),
            ('DevOps Engineer', 'Manages deployment and infrastructure'),
            ('Data Scientist', 'Analyzes data and builds machine learning models'),
            ('Mobile Developer', 'Develops mobile applications for iOS/Android')
        ]
        
        cursor.executemany(
            "INSERT INTO job_roles (role_name, description) VALUES (%s, %s)",
            roles
        )
        
        conn.commit()
        cursor.close()
        conn.close()
        print("✅ Companies and roles populated successfully")
        return True
        
    except Exception as e:
        print(f"❌ Error populating companies and roles: {e}")
        return False

def populate_sample_questions():
    """Populate sample questions for testing (minimal set)"""
    print("\n📝 Populating sample questions...")
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # Check if questions already exist
        cursor.execute("SELECT COUNT(*) FROM questions")
        existing_count = cursor.fetchone()[0]
        
        if existing_count > 0:
            print(f"ℹ️  Database already has {existing_count} questions")
            response = input("   Do you want to add more questions? (y/n): ")
            if response.lower() != 'y':
                cursor.close()
                conn.close()
                return True
        
        # Sample questions for testing (will be expanded by populate_questions_enhanced.py)
        questions = []
        
        # Get first company and role IDs
        cursor.execute("SELECT company_id FROM companies LIMIT 1")
        company_id = cursor.fetchone()[0]
        cursor.execute("SELECT role_id FROM job_roles LIMIT 1")
        role_id = cursor.fetchone()[0]
        
        # Add 5 sample MCQs
        for i in range(5):
            questions.append((
                company_id, role_id,
                f"Sample MCQ Question {i+1}: What is the capital of France?",
                'mcq', 'easy',
                json.dumps(['London', 'Paris', 'Berlin', 'Madrid']),
                '1',  # Paris is correct (index 1)
                json.dumps(['capital', 'France', 'geography']),
                json.dumps(['geography', 'basics'])
            ))
        
        # Add 5 sample theoretical questions
        for i in range(5):
            questions.append((
                company_id, role_id,
                f"Sample Theoretical Question {i+1}: Explain the concept of variables in programming.",
                'descriptive', 'easy',
                None,
                "Variables are containers that store data values. They have a name, type, and value that can change during program execution.",
                json.dumps(['variables', 'data', 'storage', 'programming', 'values']),
                json.dumps(['programming', 'fundamentals'])
            ))
        
        cursor.executemany(
            """INSERT INTO questions 
               (company_id, role_id, question_text, question_type, difficulty_level, 
                options, correct_answer, keywords, category_tags)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)""",
            questions
        )
        
        conn.commit()
        cursor.close()
        conn.close()
        print(f"✅ Added {len(questions)} sample questions")
        return True
        
    except Exception as e:
        print(f"❌ Error populating questions: {e}")
        return False

def verify_setup():
    """Verify the setup is complete"""
    print("\n🔍 Verifying setup...")
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # Check counts
        cursor.execute("SELECT COUNT(*) FROM companies")
        companies_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM job_roles")
        roles_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM questions")
        questions_count = cursor.fetchone()[0]
        
        cursor.close()
        conn.close()
        
        print(f"   Companies: {companies_count}")
        print(f"   Job Roles: {roles_count}")
        print(f"   Questions: {questions_count}")
        
        if companies_count > 0 and roles_count > 0 and questions_count > 0:
            print("✅ Setup verification passed!")
            return True
        else:
            print("⚠️  Setup incomplete - some data is missing")
            return False
            
    except Exception as e:
        print(f"❌ Verification error: {e}")
        return False

def main():
    print("=" * 60)
    print("🚀 MockMate Complete System Setup")
    print("=" * 60)
    
    # Step 1: Test connection
    if not test_mysql_connection():
        print("\n❌ Setup aborted due to connection issues")
        print("\nTroubleshooting steps:")
        print("1. Start MySQL service: 'net start MySQL'")
        print("2. Or start XAMPP/WAMP control panel")
        print("3. Check credentials in DB_CONFIG (line 12-17)")
        sys.exit(1)
    
    # Step 2: Initialize database
    if not init_database():
        print("\n❌ Setup aborted due to database initialization failure")
        sys.exit(1)
    
    # Step 3: Populate companies and roles
    if not populate_companies_and_roles():
        print("\n❌ Setup aborted due to companies/roles population failure")
        sys.exit(1)
    
    # Step 4: Populate sample questions
    if not populate_sample_questions():
        print("\n❌ Setup aborted due to questions population failure")
        sys.exit(1)
    
    # Step 5: Verify setup
    if not verify_setup():
        print("\n⚠️  Setup completed with warnings")
    else:
        print("\n" + "=" * 60)
        print("🎉 MockMate System Setup Complete!")
        print("=" * 60)
        print("\nNext steps:")
        print("1. Run populate_questions_enhanced.py for more questions")
        print("2. Install spaCy: pip install spacy")
        print("3. Download model: python -m spacy download en_core_web_sm")
        print("4. Start app: python app.py")
        print("5. Access: http://localhost:5000")
        print("=" * 60)

if __name__ == "__main__":
    main()
