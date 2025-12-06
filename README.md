# 🎯 MockMate - Professional Interview Assessment Platform

A comprehensive 3-round interview assessment system with AI-powered evaluation, intelligent question management, and detailed performance reporting.

## ✨ Features

### Core Functionality
- **3-Round Interview Structure**: Aptitude, Technical, and HR rounds (5 questions each)
- **Smart Question Management**: Fisher-Yates shuffle with anti-repetition algorithm
- **AI-Powered Evaluation**: Semantic similarity matching for theoretical answers
- **Interactive Avatar**: TalkingHead.js 3D interviewer avatar with speech synthesis
- **Comprehensive Reports**: Detailed performance analysis with charts and PDF export
- **Session Management**: Auto-save with browser refresh restoration

### Question Distribution Per Round
- 2 MCQ questions (Easy, Moderate)
- 3 Theoretical questions (Easy, Moderate, Difficult)
- **Total**: 15 questions across 3 rounds

### Advanced Features
- Real-time voice input for answers
- Video/audio monitoring (camera & microphone)
- Progress tracking with visual indicators
- Timed question responses
- Session timeout warnings (45 min inactivity)
- Mobile-responsive design

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- MySQL Server 5.7+ (or XAMPP/WAMP with MySQL)
- Modern web browser (Chrome/Firefox/Edge)

### Installation

#### Step 1: Clone/Download Project
```bash
cd D:\MockMate
```

#### Step 2: Install Python Dependencies
```bash
pip install flask flask-cors mysql-connector-python spacy
python -m spacy download en_core_web_sm
```

#### Step 3: Start MySQL Server
**Option A: Windows Service**
```bash
net start MySQL
```

**Option B: XAMPP/WAMP**
- Start XAMPP Control Panel
- Click "Start" next to MySQL

#### Step 4: Configure Database Credentials
Edit `setup_complete_system.py` (lines 12-17) if your MySQL credentials differ:
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'your_password_here',  # Update this
    'database': 'mockmate'
}
```

Also update `app.py` (lines 15-20) with the same credentials.

#### Step 5: Initialize Database
```bash
python setup_complete_system.py
```

This will:
- Create `mockmate` database
- Create all necessary tables
- Populate 10 companies and 10 job roles
- Add 10 sample questions for testing

#### Step 6: Populate Enhanced Question Set (Optional but Recommended)
```bash
python populate_questions_enhanced.py
```

This adds:
- 50+ MCQ questions per role
- 30+ theoretical questions per role
- Proper keywords for AI evaluation

#### Step 7: Start Application
```bash
python app.py
```

#### Step 8: Access Application
Open browser and navigate to:
```
http://localhost:5000
```

---

## 📖 User Guide

### Registration & Login
1. Navigate to http://localhost:5000
2. Click "Register" to create account
3. Fill in: Username, Email, Full Name, Password
4. Login with credentials

### Starting Interview
1. From dashboard, click "Start New Interview"
2. Select:
   - Company (e.g., Google, Microsoft)
   - Job Role (e.g., Frontend Developer)
   - Difficulty Level (Easy, Moderate, Difficult)
3. Click "Start Interview"

### During Interview

#### Round Structure
- **Round 1 - Aptitude**: 5 questions (2 MCQ + 3 Theoretical)
- **Round 2 - Technical**: 5 questions (2 MCQ + 3 Theoretical)
- **Round 3 - HR**: 5 questions (2 MCQ + 3 Theoretical)

#### Controls
- **Submit Answer**: Submit current answer and move to next question
- **Skip Question**: Skip without answering (warning prompt)
- **End Interview**: End session early (confirmation required)
- **Voice Input**: Use microphone to dictate answers
- **Camera/Mic Toggle**: Enable/disable video monitoring

#### Avatar Interaction
- **Mute**: Silence avatar speech
- **Skip Speech**: Skip current question narration
- **Speed Control**: Adjust speech rate (0.75x - 1.25x)

### Viewing Report
After completing interview:
1. Click "View Report" from completion modal
2. Review performance metrics:
   - Overall score and grade
   - Round-wise breakdown
   - Question-by-question analysis
   - Strengths & weaknesses
   - Personalized recommendations
   - Skills assessment

### Report Actions
- **Download PDF**: Export full report with charts
- **Print**: Print-friendly version
- **Retake Interview**: Same company/role/difficulty
- **New Interview**: Different configuration
- **Dashboard**: Return to main menu

---

## 🛠️ Technical Architecture

### Tech Stack
- **Backend**: Python 3 + Flask
- **Database**: MySQL 5.7+
- **Frontend**: Vanilla JavaScript (ES6+)
- **Charts**: Chart.js
- **PDF Export**: jsPDF + html2canvas
- **Avatar**: TalkingHead.js + Ready Player Me
- **AI/NLP**: spaCy (en_core_web_sm)

### Database Schema

#### Tables
1. **users**: User accounts
2. **companies**: Company master data
3. **job_roles**: Job role master data
4. **questions**: Question bank with tracking
5. **interview_sessions**: Session management
6. **user_responses**: Answer submissions

#### Key Fields in `questions` Table
```sql
question_id INT PRIMARY KEY
question_text TEXT
question_type ENUM('mcq', 'descriptive')
difficulty_level ENUM('easy', 'moderate', 'difficult')
options JSON  -- MCQ options array
correct_answer TEXT  -- MCQ: index, Theoretical: reference answer
keywords JSON  -- For semantic matching
usage_count INT  -- Anti-repetition tracking
last_used_at TIMESTAMP  -- LRU algorithm
```

### AI Answer Evaluation Algorithm

#### MCQ Scoring
- **Binary**: 0 (incorrect) or 100 (correct)
- No immediate feedback during interview
- Correct answer revealed in report only

#### Theoretical Scoring
```python
# Weighted combination
final_score = 0.65 * semantic_similarity + 0.35 * keyword_coverage

# Accuracy bands (1-10)
9-10: Comprehensive (≥85% match)
7-8:  Good understanding (≥70% match)
5-6:  Partial understanding (≥50% match)
3-4:  Significant gaps (≥30% match)
1-2:  Incorrect (<30% match)
```

**Semantic Similarity**:
- Primary: spaCy vector similarity (if installed)
- Fallback: Bag-of-words cosine similarity

**Keyword Coverage**:
- Counts matching keywords from reference list
- Percentage of keywords found in answer

### Anti-Repetition Algorithm

#### Priority Order
1. **Never used**: `last_used_at IS NULL`
2. **Used >24h ago**: Oldest first
3. **Used <24h**: Least recently used first

#### Session Tracking
- Excludes questions already asked in current session
- Updates `usage_count` and `last_used_at` on submission
- Ensures balanced difficulty distribution per round

---

## 📊 API Endpoints

### Authentication
```
POST /api/register
POST /api/login
POST /api/logout
```

### Interview Management
```
GET  /api/companies
GET  /api/roles
POST /api/start-interview
POST /api/round-questions
POST /api/submit-answer
POST /api/complete-interview
```

### Reporting
```
GET /api/interview-history
GET /api/report/{session_id}
```

---

## 🎨 Customization

### Modifying Question Distribution
Edit `app.py` (lines 582-588):
```python
slots = [
    ("mcq", "easy"),
    ("mcq", "moderate"),
    ("descriptive", "easy"),
    ("descriptive", "moderate"),
    ("descriptive", "difficult"),
]
```

### Adjusting AI Evaluation Weights
Edit `app.py` (line 470):
```python
# Current: 65% semantic, 35% keywords
final_0_1 = 0.65 * semantic_score + 0.35 * keyword_score

# To prioritize keywords:
final_0_1 = 0.50 * semantic_score + 0.50 * keyword_score
```

### Changing Session Timeout
Edit `static/interview.js` (line 846):
```javascript
const fortyFiveMinutes = 45 * 60 * 1000;  // 45 minutes
// Change to 30 minutes:
const thirtyMinutes = 30 * 60 * 1000;
```

### Configuring Avatar
Edit `templates/interview.html` (line 160):
```javascript
avatar: "https://models.readyplayer.me/YOUR_AVATAR_ID.glb",
```

**Creating Avatar**:
1. Visit https://readyplayer.me/
2. Create professional female avatar
3. Enable ARKit blendshapes for lip-sync
4. Copy .glb URL and update code

---

## 🐛 Troubleshooting

### MySQL Connection Errors

**Error**: `Access denied for user 'root'@'localhost'`
**Solution**: Update password in `DB_CONFIG` in both `setup_complete_system.py` and `app.py`

**Error**: `Can't connect to MySQL server`
**Solution**: Start MySQL service
```bash
# Windows
net start MySQL

# Or use XAMPP/WAMP control panel
```

### Questions Not Loading

**Check 1**: Verify questions exist
```bash
python -c "import mysql.connector; conn = mysql.connector.connect(host='localhost', user='root', password='root123', database='mockmate'); cursor = conn.cursor(); cursor.execute('SELECT COUNT(*) FROM questions'); print(f'Questions: {cursor.fetchone()[0]}')"
```

**Check 2**: Run populate script
```bash
python populate_questions_enhanced.py
```

### AI Evaluation Returning Low Scores

**Solution**: Install spaCy for better semantic matching
```bash
pip install spacy
python -m spacy download en_core_web_sm
```

### PDF Download Fails

**Check**: Browser console for errors  
**Solution**: Ensure CDN libraries load (Chart.js, html2canvas, jsPDF)  
**Alternative**: Use Print button

### Avatar Not Speaking

**Solution 1**: Check browser supports Speech Synthesis API (Chrome recommended)  
**Solution 2**: Verify Ready Player Me avatar URL is valid  
**Solution 3**: Check browser console for TalkingHead.js errors  
**Alternative**: Disable avatar and use text-only mode

---

## 📝 Adding Custom Questions

### Manual Addition via Python Script
```python
import mysql.connector
import json

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='root123',
    database='mockmate'
)
cursor = conn.cursor()

# Add MCQ
cursor.execute("""
    INSERT INTO questions 
    (company_id, role_id, question_text, question_type, difficulty_level, 
     options, correct_answer, keywords, category_tags)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
""", (
    1,  # company_id
    1,  # role_id
    "What is React?",
    'mcq',
    'easy',
    json.dumps(['A library', 'A framework', 'A database', 'A language']),
    '0',  # Index of correct answer
    json.dumps(['react', 'javascript', 'frontend']),
    json.dumps(['frontend', 'frameworks'])
))

# Add Theoretical
cursor.execute("""
    INSERT INTO questions 
    (company_id, role_id, question_text, question_type, difficulty_level, 
     correct_answer, keywords, category_tags)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
""", (
    1,  # company_id
    1,  # role_id
    "Explain the virtual DOM in React.",
    'descriptive',
    'moderate',
    "The virtual DOM is a lightweight copy of the actual DOM. React uses it to efficiently update the UI by comparing changes and only updating what's necessary.",
    json.dumps(['virtual dom', 'react', 'performance', 'diffing', 'reconciliation']),
    json.dumps(['frontend', 'react'])
))

conn.commit()
cursor.close()
conn.close()
```

---

## 🔐 Security Considerations

### Current Implementation
- Password hashing: SHA-256 (basic)
- Session management: Flask sessions
- SQL injection protection: Parameterized queries
- XSS protection: Proper HTML escaping

### Production Recommendations
1. **Use bcrypt for password hashing**:
```bash
pip install bcrypt
```

2. **Enable HTTPS** with SSL certificates

3. **Add rate limiting**:
```bash
pip install flask-limiter
```

4. **Implement CSRF tokens**

5. **Add input validation & sanitization**

6. **Use environment variables** for sensitive config

---

## 📈 Performance Optimization

### Database
- Add indexes on frequently queried columns:
```sql
CREATE INDEX idx_session_user ON interview_sessions(user_id);
CREATE INDEX idx_response_session ON user_responses(session_id);
CREATE INDEX idx_questions_usage ON questions(last_used_at, usage_count);
```

### Frontend
- Lazy load charts (load Chart.js only on report page)
- Implement Web Workers for PDF generation
- Cache API responses where appropriate

### Backend
- Enable Flask caching:
```bash
pip install flask-caching
```

- Use connection pooling for MySQL
- Implement request debouncing

---

## 🤝 Contributing

### Adding New Features
1. Create feature branch
2. Follow existing code patterns
3. Test thoroughly
4. Update documentation
5. Submit pull request

### Reporting Issues
Include:
- Error message/stack trace
- Steps to reproduce
- Browser/OS information
- Database query results (if relevant)

---

## 📄 License

This project is for educational purposes. Modify and use as needed for your requirements.

---

## 📞 Support

For issues or questions:
1. Check this README
2. Review `IMPLEMENTATION_GUIDE.md`
3. Check browser console for errors
4. Verify MySQL is running
5. Test with minimal configuration

---

## 🎓 Credits

- **Flask**: Web framework
- **MySQL**: Database
- **Chart.js**: Data visualization
- **TalkingHead.js**: 3D avatar
- **Ready Player Me**: Avatar creation
- **spaCy**: NLP processing
- **jsPDF & html2canvas**: PDF generation

---

## 📌 Version History

### v2.0 (Current)
- ✅ Enhanced report with advanced charts
- ✅ AI-powered answer evaluation
- ✅ Anti-repetition algorithm
- ✅ TalkingHead avatar integration
- ✅ PDF export functionality
- ✅ Session persistence

### v1.0
- Basic interview flow
- Simple question database
- Basic reporting

---

**Last Updated**: December 2025  
**Status**: Production Ready ✅

---

## Quick Command Reference

```bash
# Setup
python setup_complete_system.py

# Populate questions
python populate_questions_enhanced.py

# Install spaCy
pip install spacy
python -m spacy download en_core_web_sm

# Start application
python app.py

# Access
http://localhost:5000
```

**Happy Interviewing! 🎯**
