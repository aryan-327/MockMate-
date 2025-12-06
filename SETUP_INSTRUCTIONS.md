# MockMate AI Interview System - Setup Instructions

## 🎯 Complete AI-Powered Mock Interview Platform

MockMate is a comprehensive interview preparation system with:
- ✅ Authentication system with user sessions
- ✅ Company/role-specific questions (Google, Microsoft, Meta, etc.)
- ✅ Video integration with lip-sync AI interviewer
- ✅ Professional reporting with detailed analysis
- ✅ Interview history tracking
- ✅ Real-time speech synthesis and recognition
- ✅ Responsive design and clean UI

## 📋 Prerequisites

Before running MockMate, ensure you have:

1. **Python 3.8 or higher**
2. **MySQL Server** (local or remote)
3. **Web browser** with microphone/camera access

## 🚀 Installation Steps

### 1. Install Dependencies

```bash
pip install flask mysql-connector-python flask-session
```

### 2. Database Setup

1. **Create MySQL Database:**
```sql
CREATE DATABASE mockmate_db;
```

2. **Update Database Configuration:**
   - Open `app.py`
   - Update the database connection details:
```python
db_config = {
    'host': 'localhost',      # Your MySQL host
    'user': 'your_username',  # Your MySQL username  
    'password': 'your_password', # Your MySQL password
    'database': 'mockmate_db'
}
```

### 3. Initialize System

Run the setup script to create tables and populate questions:

```bash
python setup_system.py
```

This will:
- Create all necessary database tables
- Populate companies and job roles
- Add comprehensive question bank (10+ questions per role/company/difficulty)

### 4. Add Interviewer Video (Optional)

For the best experience:
1. Download a professional speaking video (MP4 format)
2. Rename it to `interviewer-video.mp4`
3. Place it in the `static` folder
4. See `static/README_VIDEO.txt` for detailed video requirements

## 🏃‍♂️ Running the Application

### Start the Flask Application

```bash
python app.py
```

The application will be available at: `http://localhost:5000`

### First Time Setup

1. **Register a new account** at `/register`
2. **Login** with your credentials
3. **Select company, role, and difficulty** on the dashboard
4. **Start your mock interview**

## 🎨 System Features

### Authentication System
- User registration and login
- Session management
- Interview history tracking

### Interview Experience
- **Three-panel layout**: AI interviewer | Questions | Your camera
- **Smart question flow**: MCQ and descriptive questions
- **Real-time evaluation**: Keyword-based scoring for descriptive answers
- **Timer system**: Global timer + per-question timing
- **Voice integration**: Text-to-speech question reading + voice input
- **Video controls**: Camera/mic toggle, mute options

### Professional Reporting
- **Comprehensive analysis**: Question-by-question breakdown
- **Performance metrics**: Accuracy, timing, score distribution
- **Strengths & weaknesses**: AI-powered analysis
- **Skill assessment**: Role-specific skill evaluation
- **Personalized recommendations**: Based on performance and role
- **Printable reports**: Professional PDF-ready format

### Question Database
- **10 major companies**: Google, Microsoft, Meta, Amazon, Apple, Netflix, Accenture, Wipro, TCS, Infosys
- **10 job roles**: Frontend, Backend, Full Stack, QA, Java, Python, UI/UX, DevOps, Data Science, Mobile
- **3 difficulty levels**: Easy, Moderate, Difficult
- **10 questions per combination**: Company + Role + Difficulty specific

## 📁 Project Structure

```
MockMate/
├── app.py                  # Main Flask application
├── setup_system.py        # Database initialization
├── populate_questions_pro.py # Question bank population
├── templates/
│   ├── login.html         # Login page
│   ├── register.html      # Registration page
│   ├── dashboard.html     # Main dashboard
│   ├── interview.html     # Interview interface
│   └── report.html        # Report display
├── static/
│   ├── style.css          # Complete CSS styling
│   ├── auth.js           # Authentication logic
│   ├── dashboard.js      # Dashboard functionality
│   ├── interview.js      # Interview management
│   ├── report.js         # Report generation
│   └── interviewer-video.mp4  # AI interviewer video (add this)
└── SETUP_INSTRUCTIONS.md  # This file
```

## 🔧 Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Verify MySQL is running
   - Check database credentials in `app.py`
   - Ensure `mockmate_db` database exists

2. **No Questions Loading**
   - Run `python setup_system.py` again
   - Check if questions table is populated
   - Verify foreign key relationships

3. **Video Not Playing**
   - Add `interviewer-video.mp4` to static folder
   - Check browser permissions for autoplay
   - Ensure video format is compatible

4. **Microphone/Camera Issues**
   - Grant browser permissions
   - Use HTTPS for production (required for media access)
   - Check browser compatibility

5. **Session Issues**
   - Clear browser cookies
   - Restart Flask application
   - Check session configuration in `app.py`

### Browser Requirements

- **Chrome/Edge**: Full functionality
- **Firefox**: Good support (may need permission grants)
- **Safari**: Limited speech synthesis voices
- **Mobile**: Responsive design but desktop recommended

## 🎯 Usage Flow

1. **Registration/Login** → **Dashboard** → **Select Company/Role/Difficulty**
2. **Start Interview** → **Answer Questions** → **Complete Interview**
3. **View Report** → **Analyze Performance** → **Practice More**

## 📊 Database Schema

- `users`: Authentication and profile data
- `companies`: Company information and descriptions
- `job_roles`: Role details and requirements
- `questions`: Company/role/difficulty specific questions
- `interview_sessions`: Session tracking and scores
- `user_responses`: Individual answer analysis

## 🔒 Security Features

- Password hashing (consider adding in production)
- SQL injection prevention
- Session management
- CSRF protection (add for production)
- Input validation and sanitization

## 🚀 Production Deployment

For production deployment:

1. **Use environment variables** for database credentials
2. **Enable HTTPS** for media device access
3. **Add CSRF protection**
4. **Implement proper password hashing**
5. **Set up proper session security**
6. **Add rate limiting**
7. **Configure proper error handling**

## 🤝 Support

For issues or questions:
1. Check troubleshooting section
2. Verify all setup steps completed
3. Check browser console for errors
4. Ensure database is properly initialized

---

**MockMate** - Professional AI Interview Preparation System
*Prepare smart, Interview confidently, Succeed professionally*