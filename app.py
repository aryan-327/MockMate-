from flask import Flask, request, jsonify, render_template, session, redirect, url_for
from flask_cors import CORS
import mysql.connector
import json
import hashlib
from datetime import datetime, timedelta
import secrets
import random

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
CORS(app)

# Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root', 
    'password': '@Aruna123',
    'database': 'mockmate_pro'
}

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

def init_database():
    """Initialize database with proper schema"""
    try:
        # Create database
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}")
        cursor.close()
        conn.close()
        
        # Connect to created database
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Create tables matching ER diagram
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
            """,
        ]
        
        for table_sql in tables:
            cursor.execute(table_sql)
        
        # Ensure new columns exist for questions table when upgrading an existing DB
        cursor.execute("SHOW COLUMNS FROM questions LIKE 'category_tags'")
        if not cursor.fetchone():
            cursor.execute("ALTER TABLE questions ADD COLUMN category_tags JSON NULL")
        
        cursor.execute("SHOW COLUMNS FROM questions LIKE 'usage_count'")
        if not cursor.fetchone():
            cursor.execute("ALTER TABLE questions ADD COLUMN usage_count INT NOT NULL DEFAULT 0")
        
        cursor.execute("SHOW COLUMNS FROM questions LIKE 'last_used_at'")
        if not cursor.fetchone():
            cursor.execute("ALTER TABLE questions ADD COLUMN last_used_at TIMESTAMP NULL")
        
        # Ensure new columns exist for user_responses table when upgrading an existing DB
        cursor.execute("SHOW COLUMNS FROM user_responses LIKE 'round_number'")
        if not cursor.fetchone():
            cursor.execute("ALTER TABLE user_responses ADD COLUMN round_number TINYINT NULL AFTER question_id")
        
        cursor.execute("SHOW COLUMNS FROM user_responses LIKE 'question_topic'")
        if not cursor.fetchone():
            cursor.execute("ALTER TABLE user_responses ADD COLUMN question_topic VARCHAR(100) NULL AFTER round_number")
        
        conn.commit()
        cursor.close()
        conn.close()
        print("✅ Database initialized successfully")
        
    except Exception as e:
        print(f"❌ Database initialization error: {e}")

def populate_companies_and_roles():
    """Populate companies and job roles"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Check if already populated
        cursor.execute("SELECT COUNT(*) FROM companies")
        if cursor.fetchone()[0] > 0:
            cursor.close()
            conn.close()
            return
        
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
        
    except Exception as e:
        print(f"❌ Error populating companies and roles: {e}")

# Authentication Routes
@app.route('/')
def home():
    return render_template('login.html')

@app.route('/register')
def register_page():
    return render_template('register.html')

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect('/')
    return render_template('dashboard.html')

@app.route('/interview')
def interview():
    if 'user_id' not in session:
        return redirect('/')
    return render_template('interview.html')

@app.route('/report')
def report():
    if 'user_id' not in session:
        return redirect('/')
    return render_template('report.html')

# API Routes
@app.route('/api/register', methods=['POST'])
def api_register():
    try:
        data = request.json
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        full_name = data.get('full_name')
        
        if not all([username, email, password, full_name]):
            return jsonify({'success': False, 'message': 'All fields required'}), 400
        
        # Hash password
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            "INSERT INTO users (username, email, password_hash, full_name) VALUES (%s, %s, %s, %s)",
            (username, email, password_hash, full_name)
        )
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Registration successful'})
        
    except mysql.connector.IntegrityError:
        return jsonify({'success': False, 'message': 'Username or email already exists'}), 400
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/login', methods=['POST'])
def api_login():
    try:
        data = request.json
        username = data.get('username')
        password = data.get('password')
        
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute(
            "SELECT user_id, username, full_name FROM users WHERE username = %s AND password_hash = %s",
            (username, password_hash)
        )
        
        user = cursor.fetchone()
        cursor.close()
        conn.close()
        
        if user:
            session['user_id'] = user['user_id']
            session['username'] = user['username']
            session['full_name'] = user['full_name']
            return jsonify({'success': True, 'message': 'Login successful'})
        else:
            return jsonify({'success': False, 'message': 'Invalid credentials'}), 401
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/logout', methods=['POST'])
def api_logout():
    session.clear()
    return jsonify({'success': True, 'message': 'Logged out successfully'})

@app.route('/api/companies', methods=['GET'])
def get_companies():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM companies ORDER BY company_name")
        companies = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify({'companies': companies})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/roles', methods=['GET'])
def get_roles():
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM job_roles ORDER BY role_name")
        roles = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify({'roles': roles})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/start-interview', methods=['POST'])
def start_interview():
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Not authenticated'}), 401
    
    try:
        data = request.json
        company_id = data.get('company_id')
        role_id = data.get('role_id')
        difficulty = data.get('difficulty')
        
        # Generate session ID
        session_id = f"{session['user_id']}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            """INSERT INTO interview_sessions 
               (session_id, user_id, company_id, role_id, difficulty_level) 
               VALUES (%s, %s, %s, %s, %s)""",
            (session_id, session['user_id'], company_id, role_id, difficulty)
        )
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({
            'success': True, 
            'session_id': session_id,
            'message': 'Interview started successfully'
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

def fisher_yates_shuffle(items):
    """In-place Fisher–Yates shuffle returning a new shuffled list."""
    items = list(items)
    for i in range(len(items) - 1, 0, -1):
        j = random.randint(0, i)
        items[i], items[j] = items[j], items[i]
    return items


# Optional spaCy NLP model for semantic similarity (best-effort; may fall back)
try:
    import spacy  # type: ignore
    try:
        _NLP = spacy.load("en_core_web_sm")
    except Exception:
        _NLP = None
except Exception:
    _NLP = None


def _cosine_similarity(vec1, vec2):
    """Compute cosine similarity between two 1D lists of numbers."""
    if not vec1 or not vec2 or len(vec1) != len(vec2):
        return 0.0
    import math
    dot = sum(a * b for a, b in zip(vec1, vec2))
    norm1 = math.sqrt(sum(a * a for a in vec1))
    norm2 = math.sqrt(sum(b * b for b in vec2))
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return dot / (norm1 * norm2)


def evaluate_descriptive_answer(user_answer: str, keywords_raw, reference_text: str):
    """Evaluate a descriptive answer using keyword coverage and semantic similarity.

    Returns (score_0_100, accuracy_band_1_10).
    """
    user_answer = (user_answer or "").strip()
    reference_text = (reference_text or "").strip()

    # Keyword coverage
    try:
        import json as _json
        if isinstance(keywords_raw, str):
            keywords = _json.loads(keywords_raw)
        else:
            keywords = keywords_raw or []
    except Exception:
        keywords = []

    keywords = [k.strip().lower() for k in keywords if k]
    answer_lower = user_answer.lower()

    found_keywords = 0
    if keywords:
        for kw in keywords:
            if kw in answer_lower:
                found_keywords += 1
        keyword_coverage = found_keywords / len(keywords)
    else:
        keyword_coverage = 0.5  # neutral default when no keywords are defined

    # Semantic similarity (best effort)
    semantic_similarity = 0.0
    try:
        if _NLP is not None and user_answer and reference_text:
            doc_user = _NLP(user_answer)
            doc_ref = _NLP(reference_text)
            # spaCy's built-in similarity uses vector representations
            semantic_similarity = float(doc_user.similarity(doc_ref))
        else:
            # Fallback: simple bag-of-words cosine similarity
            if user_answer and reference_text:
                from collections import Counter
                user_tokens = [t.lower() for t in user_answer.split()]
                ref_tokens = [t.lower() for t in reference_text.split()]
                all_tokens = sorted(set(user_tokens) | set(ref_tokens))
                user_vec = [Counter(user_tokens)[t] for t in all_tokens]
                ref_vec = [Counter(ref_tokens)[t] for t in all_tokens]
                semantic_similarity = _cosine_similarity(user_vec, ref_vec)
    except Exception as e:
        print(f"Semantic similarity error: {e}")
        semantic_similarity = 0.0

    # Combine metrics: weight semantic more, but require decent keyword coverage
    # Normalize both to [0,1]
    keyword_score = max(0.0, min(1.0, keyword_coverage))
    semantic_score = max(0.0, min(1.0, semantic_similarity))

    if not user_answer:
        final_0_1 = 0.0
    else:
        final_0_1 = 0.65 * semantic_score + 0.35 * keyword_score

    score_0_100 = final_0_1 * 100.0

    # Map to 1–10 accuracy band
    # 9–10: >= 0.85
    # 7–8: >= 0.7
    # 5–6: >= 0.5
    # 3–4: >= 0.3
    # 1–2: otherwise
    if final_0_1 >= 0.9:
        band = 10
    elif final_0_1 >= 0.85:
        band = 9
    elif final_0_1 >= 0.75:
        band = 8
    elif final_0_1 >= 0.7:
        band = 7
    elif final_0_1 >= 0.6:
        band = 6
    elif final_0_1 >= 0.5:
        band = 5
    elif final_0_1 >= 0.4:
        band = 4
    elif final_0_1 >= 0.3:
        band = 3
    elif final_0_1 >= 0.15:
        band = 2
    else:
        band = 1

    return score_0_100, band



def select_candidate_question(cursor, company_id, role_id, question_type, difficulty_level, excluded_ids):
    """Select a single question honoring anti-repetition and LRU rules.

    Priority order:
    1. Questions never used (last_used_at IS NULL)
    2. Questions used more than 24 hours ago (older first)
    3. Questions used within last 24 hours (least recently used first)

    Within each priority band we randomize selection using Fisher–Yates.
    """
    params = [company_id, role_id]
    where_clauses = ["company_id = %s", "role_id = %s"]

    if question_type:
        where_clauses.append("question_type = %s")
        params.append(question_type)

    if difficulty_level:
        where_clauses.append("difficulty_level = %s")
        params.append(difficulty_level)

    if excluded_ids:
        placeholders = ",".join(["%s"] * len(excluded_ids))
        where_clauses.append(f"question_id NOT IN ({placeholders})")
        params.extend(list(excluded_ids))

    where_sql = " AND ".join(where_clauses)

    query = f"""
        SELECT *
        FROM questions
        WHERE {where_sql}
        ORDER BY
            CASE
                WHEN last_used_at IS NULL THEN 0
                WHEN last_used_at < NOW() - INTERVAL 1 DAY THEN 1
                ELSE 2
            END ASC,
            usage_count ASC,
            last_used_at ASC
        LIMIT 50
    """

    cursor.execute(query, tuple(params))
    candidates = cursor.fetchall()
    if not candidates:
        return None

    shuffled = fisher_yates_shuffle(candidates)
    return shuffled[0]


def generate_round_questions(session_id, company_id, role_id, round_number, total_questions=5):
    """Generate a balanced set of questions for a given round.

    - Enforces 2 MCQ + 3 descriptive questions per round (5 total)
    - Ensures per-session anti-repetition using user_responses
    - Prioritizes least-recently-used questions in the last 24 hours
    - Balances difficulty per round: easy, moderate and difficult mix
    """
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        # Questions already used in this interview session
        cursor.execute(
            "SELECT question_id FROM user_responses WHERE session_id = %s",
            (session_id,)
        )
        used_rows = cursor.fetchall()
        used_ids = {row["question_id"] for row in used_rows}

        selected_questions = []
        selected_ids = set()

        # Slots: (question_type, difficulty_level)
        # 2 MCQ: easy, moderate; 3 descriptive: easy, moderate, difficult
        slots = [
            ("mcq", "easy"),
            ("mcq", "moderate"),
            ("descriptive", "easy"),
            ("descriptive", "moderate"),
            ("descriptive", "difficult"),
        ]

        for q_type, difficulty in slots:
            excluded_ids = used_ids.union(selected_ids)
            question = select_candidate_question(
                cursor,
                company_id=company_id,
                role_id=role_id,
                question_type=q_type,
                difficulty_level=difficulty,
                excluded_ids=excluded_ids,
            )

            # Fallbacks: relax difficulty then type if needed
            if not question:
                question = select_candidate_question(
                    cursor,
                    company_id=company_id,
                    role_id=role_id,
                    question_type=q_type,
                    difficulty_level=None,
                    excluded_ids=excluded_ids,
                )

            if not question:
                question = select_candidate_question(
                    cursor,
                    company_id=company_id,
                    role_id=role_id,
                    question_type=None,
                    difficulty_level=None,
                    excluded_ids=excluded_ids,
                )

            if question and question["question_id"] not in selected_ids:
                selected_questions.append(question)
                selected_ids.add(question["question_id"])

        # If for some reason we still have fewer than requested, try to top up
        while len(selected_questions) < total_questions:
            extra = select_candidate_question(
                cursor,
                company_id=company_id,
                role_id=role_id,
                question_type=None,
                difficulty_level=None,
                excluded_ids=used_ids.union(selected_ids),
            )
            if not extra:
                break
            selected_questions.append(extra)
            selected_ids.add(extra["question_id"])

        return selected_questions

    finally:
        cursor.close()
        conn.close()


@app.route('/api/round-questions', methods=['POST'])
def api_round_questions():
    """Return a balanced, non-repeating set of questions for a specific round."""
    try:
        data = request.json or {}
        session_id = data.get('session_id')
        company_id = data.get('company_id')
        role_id = data.get('role_id')
        round_number = int(data.get('round_number', 1))

        if not all([session_id, company_id, role_id]):
            return jsonify({'success': False, 'message': 'session_id, company_id and role_id are required'}), 400

        questions = generate_round_questions(
            session_id=session_id,
            company_id=company_id,
            role_id=role_id,
            round_number=round_number,
            total_questions=5,
        )

        return jsonify({
            'success': True,
            'round': round_number,
            'questions': questions,
            'question_count': len(questions),
        })

    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/questions/<company_id>/<role_id>/<difficulty>', methods=['GET'])
def get_questions(company_id, role_id, difficulty):
    """Legacy endpoint: returns random questions without advanced anti-repetition.

    Kept for backward compatibility with existing frontend code. New flows should use
    /api/round-questions instead.
    """
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute(
            """SELECT q.*, c.company_name, r.role_name 
               FROM questions q
               JOIN companies c ON q.company_id = c.company_id
               JOIN job_roles r ON q.role_id = r.role_id
               WHERE q.company_id = %s AND q.role_id = %s AND q.difficulty_level = %s
               ORDER BY RAND() LIMIT 10""",
            (company_id, role_id, difficulty)
        )
        
        questions = cursor.fetchall()
        cursor.close()
        conn.close()
        
        return jsonify({'questions': questions})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/submit-answer', methods=['POST'])
def submit_answer():
    """Handle MCQ and theoretical answer submission with AI-style scoring.

    MCQ:
        - Single-correct, scored 0 or 100.

    Descriptive:
        - Combines keyword coverage and semantic similarity (if spaCy is available).
        - Maps final score to a 1–10 accuracy band as per the spec.
    """
    try:
        data = request.json
        session_id = data.get('session_id')
        question_id = data.get('question_id')
        user_answer = (data.get('answer') or '').strip()
        time_taken = data.get('time_taken', 0)
        round_num = int(data.get('round', 1))
        round_type = data.get('round_type', 'general')
        
        if not all([session_id, question_id, user_answer]):
            return jsonify({'success': False, 'message': 'Missing required fields'}), 400
        
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        # Get question details
        cursor.execute(
            "SELECT question_type, correct_answer, keywords, options, question_text FROM questions WHERE question_id = %s",
            (question_id,)
        )
        question = cursor.fetchone()
        
        if not question:
            return jsonify({'success': False, 'message': 'Question not found'}), 404
        
        # Calculate score
        score = 0.0
        is_correct = False
        accuracy_band = None  # 1–10 for descriptive questions
        
        if question['question_type'] == 'mcq':
            # MCQ scoring: 0 or 100, but no immediate feedback of correctness in UI.
            try:
                correct_index = int(question['correct_answer'])
                import json as _json
                options = []
                if question['options']:
                    options = _json.loads(question['options'])
                correct_option = options[correct_index] if 0 <= correct_index < len(options) else ""
                is_correct = user_answer.strip().lower() == correct_option.strip().lower()
                score = 100.0 if is_correct else 0.0
            except Exception as e:
                print(f"MCQ evaluation error: {e}")
                is_correct = False
                score = 0.0
        else:
            # Descriptive scoring with keyword + semantic matching
            score, accuracy_band = evaluate_descriptive_answer(
                user_answer=user_answer,
                keywords_raw=question.get('keywords'),
                reference_text=question.get('correct_answer') or question.get('question_text') or ''
            )
            # Consider anything with band >= 5 as at least partially correct
            is_correct = accuracy_band is not None and accuracy_band >= 5
        
        # Save response
        cursor.execute(
            """INSERT INTO user_responses 
               (session_id, question_id, round_number, question_topic, user_answer, is_correct, score, time_taken)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s)""",
            (
                session_id,
                question_id,
                round_num,
                None,  # question_topic placeholder; can be derived from category_tags later
                user_answer,
                bool(is_correct),
                float(score),
                int(time_taken),
            )
        )

        # Update question usage tracking for anti-repetition logic
        cursor.execute(
            """UPDATE questions
                   SET usage_count = COALESCE(usage_count, 0) + 1,
                       last_used_at = NOW()
                 WHERE question_id = %s""",
            (question_id,)
        )
        
        conn.commit()
        cursor.close()
        conn.close()
        
        payload = {
            'success': True,
            'score': score,
            'is_correct': is_correct,
            'round': round_num,
            'round_type': round_type,
        }
        if accuracy_band is not None:
            payload['accuracy_band'] = accuracy_band
        
        return jsonify(payload)
        
    except Exception as e:
        print(f"Submit answer error: {e}")
        return jsonify({'success': False, 'message': str(e)}), 500


@app.route('/api/complete-interview', methods=['POST'])
def complete_interview():
    try:
        data = request.json
        session_id = data.get('session_id')
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Calculate total score
        cursor.execute(
            "SELECT AVG(score) as avg_score FROM user_responses WHERE session_id = %s",
            (session_id,)
        )
        
        avg_score = cursor.fetchone()[0] or 0
        
        # Update session
        cursor.execute(
            """UPDATE interview_sessions 
               SET status = 'completed', end_time = NOW(), total_score = %s 
               WHERE session_id = %s""",
            (avg_score, session_id)
        )
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'total_score': avg_score})
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/api/interview-history', methods=['GET'])
def get_interview_history():
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Not authenticated'}), 401
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        cursor.execute(
            """SELECT s.*, c.company_name, r.role_name
               FROM interview_sessions s
               JOIN companies c ON s.company_id = c.company_id
               JOIN job_roles r ON s.role_id = r.role_id
               WHERE s.user_id = %s
               ORDER BY s.start_time DESC""",
            (session['user_id'],)
        )
        
        history = cursor.fetchall()
        cursor.close()
        conn.close()
        
        return jsonify({'history': history})
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/report/<session_id>', methods=['GET'])
def get_report(session_id):
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Not authenticated'}), 401
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        # Get session details
        cursor.execute(
            """SELECT s.*, c.company_name, r.role_name, u.full_name
               FROM interview_sessions s
               JOIN companies c ON s.company_id = c.company_id
               JOIN job_roles r ON s.role_id = r.role_id
               JOIN users u ON s.user_id = u.user_id
               WHERE s.session_id = %s AND s.user_id = %s""",
            (session_id, session['user_id'])
        )
        
        session_data = cursor.fetchone()
        if not session_data:
            return jsonify({'error': 'Session not found'}), 404
        
        # Get detailed responses
        cursor.execute(
            """SELECT r.*, q.question_text, q.question_type, q.correct_answer, q.difficulty_level
               FROM user_responses r
               JOIN questions q ON r.question_id = q.question_id
               WHERE r.session_id = %s
               ORDER BY r.created_at""",
            (session_id,)
        )
        
        responses = cursor.fetchall()
        
        # Calculate statistics
        total_questions = len(responses)
        correct_answers = sum(1 for r in responses if r['is_correct'])
        avg_score = sum(r['score'] for r in responses) / total_questions if total_questions > 0 else 0
        total_time = sum(r['time_taken'] for r in responses)

        # Round-wise stats
        rounds = {1: [], 2: [], 3: []}
        for r in responses:
            rn = r.get('round_number') or 1
            if rn not in rounds:
                rounds[rn] = []
            rounds[rn].append(r)

        round_stats = {}
        for rn, rs in rounds.items():
            if not rs:
                round_stats[rn] = {'question_count': 0, 'avg_score': 0, 'correct_answers': 0}
            else:
                q_count = len(rs)
                round_stats[rn] = {
                    'question_count': q_count,
                    'avg_score': sum(x['score'] for x in rs) / q_count,
                    'correct_answers': sum(1 for x in rs if x['is_correct'])
                }

        # Difficulty-wise stats
        difficulty_stats = {}
        for r in responses:
            diff = r.get('difficulty_level') or 'unknown'
            bucket = difficulty_stats.setdefault(diff, {'question_count': 0, 'correct': 0, 'total_score': 0.0})
            bucket['question_count'] += 1
            bucket['total_score'] += float(r['score'])
            if r['is_correct']:
                bucket['correct'] += 1
        
        cursor.close()
        conn.close()
        
        # Add question details to responses
        enhanced_responses = []
        for response in responses:
            enhanced_response = dict(response)
            enhanced_response['question'] = {
                'question_id': response['question_id'],
                'question_text': response['question_text'],
                'question_type': response['question_type'],
                'correct_answer': response['correct_answer'],
                'difficulty_level': response['difficulty_level'],
            }
            enhanced_responses.append(enhanced_response)
        
        # Update session data with overall score
        session_data['overall_score'] = avg_score
        
        return jsonify({
            'session': session_data,
            'responses': enhanced_responses,
            'statistics': {
                'total_questions': total_questions,
                'correct_answers': correct_answers,
                'average_score': avg_score,
                'total_time': total_time,
                'accuracy': (correct_answers / total_questions * 100) if total_questions > 0 else 0,
                'rounds': round_stats,
                'difficulties': difficulty_stats,
            }
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("🚀 Initializing MockMate Professional...")
    init_database()
    populate_companies_and_roles()
    app.run(debug=True, host='0.0.0.0', port=5000)
