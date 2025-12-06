import mysql.connector
import json

# Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '@Aruna123',
    'database': 'mockmate_pro'
}

# Comprehensive question bank for each role and company
QUESTIONS_DATA = {
    'Frontend Developer': {
        'Google': {
            'easy': [
                ('What is HTML?', 'mcq', '["HyperText Markup Language", "High Tech Modern Language", "Home Text Management Language", "None"]', 'HyperText Markup Language'),
                ('Which CSS property is used to change text color?', 'mcq', '["color", "text-color", "font-color", "text-style"]', 'color'),
                ('What does CSS stand for?', 'mcq', '["Cascading Style Sheets", "Computer Style Sheets", "Creative Style Sheets", "None"]', 'Cascading Style Sheets'),
                ('Which HTML tag is used for the largest heading?', 'mcq', '["<h1>", "<h6>", "<heading>", "<header>"]', '<h1>'),
                ('Explain the box model in CSS.', 'descriptive', None, None, '["margin", "border", "padding", "content", "width", "height"]'),
            ],
            'moderate': [
                ('What is the virtual DOM in React?', 'descriptive', None, None, '["virtual", "DOM", "react", "performance", "reconciliation", "state"]'),
                ('Explain event bubbling in JavaScript.', 'descriptive', None, None, '["event", "bubbling", "capturing", "target", "propagation"]'),
                ('How does Google\'s Material Design differ from other design systems?', 'descriptive', None, None, '["material", "design", "google", "principles", "components", "consistency"]'),
                ('What are Progressive Web Apps (PWAs)?', 'descriptive', None, None, '["PWA", "service", "worker", "manifest", "offline", "mobile"]'),
                ('Describe Google\'s approach to web performance optimization.', 'descriptive', None, None, '["performance", "optimization", "lighthouse", "core", "web", "vitals"]'),
            ],
            'difficult': [
                ('How would you implement Google\'s search autocomplete feature?', 'descriptive', None, None, '["autocomplete", "debounce", "api", "caching", "performance", "user", "experience"]'),
                ('Explain Google\'s AMP (Accelerated Mobile Pages) technology.', 'descriptive', None, None, '["AMP", "accelerated", "mobile", "pages", "performance", "SEO", "constraints"]'),
                ('How would you optimize a web application for Google\'s Core Web Vitals?', 'descriptive', None, None, '["core", "web", "vitals", "LCP", "FID", "CLS", "performance", "metrics"]'),
                ('Design a component library following Google\'s Material Design principles.', 'descriptive', None, None, '["component", "library", "material", "design", "reusable", "consistent", "documentation"]'),
                ('How would you implement real-time collaboration like Google Docs?', 'descriptive', None, None, '["real-time", "collaboration", "websockets", "operational", "transform", "conflict", "resolution"]'),
            ]
        },
        'Microsoft': {
            'easy': [
                ('What is JavaScript?', 'mcq', '["Programming Language", "Markup Language", "Style Sheet", "Database"]', 'Programming Language'),
                ('Which method is used to add an element to an array in JavaScript?', 'mcq', '["push()", "add()", "insert()", "append()"]', 'push()'),
                ('What is the purpose of DOCTYPE in HTML?', 'mcq', '["Document Type Declaration", "Document Title", "Document Object", "None"]', 'Document Type Declaration'),
                ('Which CSS property controls the text size?', 'mcq', '["font-size", "text-size", "font-style", "text-style"]', 'font-size'),
                ('Explain what responsive web design means.', 'descriptive', None, None, '["responsive", "mobile", "desktop", "media", "queries", "flexible", "grid"]'),
            ],
            'moderate': [
                ('How does Microsoft\'s Fluent Design System work?', 'descriptive', None, None, '["fluent", "design", "microsoft", "materials", "motion", "depth", "light"]'),
                ('Explain TypeScript and its benefits over JavaScript.', 'descriptive', None, None, '["typescript", "static", "typing", "compile", "time", "errors", "intellisense"]'),
                ('What is Microsoft\'s approach to accessibility in web development?', 'descriptive', None, None, '["accessibility", "WCAG", "screen", "readers", "keyboard", "navigation", "inclusive"]'),
                ('How would you integrate Microsoft Graph API in a web application?', 'descriptive', None, None, '["graph", "API", "authentication", "OAuth", "permissions", "data", "access"]'),
                ('Describe Microsoft\'s Azure Static Web Apps service.', 'descriptive', None, None, '["azure", "static", "web", "apps", "deployment", "CI/CD", "serverless"]'),
            ],
            'difficult': [
                ('How would you build a Teams-like application using web technologies?', 'descriptive', None, None, '["teams", "video", "chat", "WebRTC", "signaling", "media", "streams"]'),
                ('Implement Microsoft\'s Office Online editing experience.', 'descriptive', None, None, '["office", "online", "collaborative", "editing", "operational", "transforms", "conflict"]'),
                ('How would you optimize a web app for Microsoft Edge performance?', 'descriptive', None, None, '["edge", "performance", "optimization", "chakra", "rendering", "engine", "devtools"]'),
                ('Design a SharePoint-like document management system.', 'descriptive', None, None, '["sharepoint", "document", "management", "permissions", "versioning", "metadata", "search"]'),
                ('How would you implement Microsoft\'s Power Platform components?', 'descriptive', None, None, '["power", "platform", "components", "canvas", "apps", "custom", "connectors"]'),
            ]
        }
    },
    'Backend Developer': {
        'Google': {
            'easy': [
                ('What is an API?', 'mcq', '["Application Programming Interface", "Advanced Programming Interface", "Automatic Programming Interface", "None"]', 'Application Programming Interface'),
                ('Which HTTP method is used to retrieve data?', 'mcq', '["GET", "POST", "PUT", "DELETE"]', 'GET'),
                ('What does SQL stand for?', 'mcq', '["Structured Query Language", "Simple Query Language", "Standard Query Language", "None"]', 'Structured Query Language'),
                ('Which status code indicates a successful HTTP request?', 'mcq', '["200", "404", "500", "301"]', '200'),
                ('Explain what RESTful APIs are.', 'descriptive', None, None, '["REST", "API", "stateless", "HTTP", "methods", "resources", "endpoints"]'),
            ],
            'moderate': [
                ('How does Google\'s App Engine work?', 'descriptive', None, None, '["app", "engine", "PaaS", "scaling", "deployment", "runtime", "environment"]'),
                ('Explain Google Cloud Functions and serverless computing.', 'descriptive', None, None, '["cloud", "functions", "serverless", "event", "driven", "scaling", "stateless"]'),
                ('What is Google\'s approach to microservices architecture?', 'descriptive', None, None, '["microservices", "containers", "kubernetes", "service", "mesh", "istio"]'),
                ('How would you implement Google\'s BigQuery for data analysis?', 'descriptive', None, None, '["bigquery", "data", "warehouse", "SQL", "analytics", "petabyte", "scale"]'),
                ('Describe Google\'s Cloud Spanner database.', 'descriptive', None, None, '["spanner", "globally", "distributed", "ACID", "consistency", "horizontal", "scaling"]'),
            ],
            'difficult': [
                ('How would you design Google Search\'s indexing system?', 'descriptive', None, None, '["search", "indexing", "crawling", "distributed", "storage", "ranking", "algorithms"]'),
                ('Implement Google\'s MapReduce programming model.', 'descriptive', None, None, '["mapreduce", "distributed", "computing", "parallel", "processing", "fault", "tolerance"]'),
                ('How would you build a system like Google Drive\'s file storage?', 'descriptive', None, None, '["drive", "file", "storage", "replication", "consistency", "synchronization", "conflict"]'),
                ('Design Google\'s advertising auction system.', 'descriptive', None, None, '["advertising", "auction", "real-time", "bidding", "targeting", "revenue", "optimization"]'),
                ('How would you implement Google\'s load balancing at scale?', 'descriptive', None, None, '["load", "balancing", "traffic", "distribution", "health", "checks", "failover"]'),
            ]
        },
        'Microsoft': {
            'easy': [
                ('What is a database?', 'mcq', '["Data storage system", "Programming language", "Web server", "None"]', 'Data storage system'),
                ('Which language is primarily used for .NET development?', 'mcq', '["C#", "Java", "Python", "Ruby"]', 'C#'),
                ('What does CRUD stand for?', 'mcq', '["Create Read Update Delete", "Create Retrieve Update Delete", "Create Read Upload Delete", "None"]', 'Create Read Update Delete'),
                ('Which protocol is commonly used for web APIs?', 'mcq', '["HTTP", "FTP", "SMTP", "POP3"]', 'HTTP'),
                ('Explain what MVC architecture means.', 'descriptive', None, None, '["MVC", "model", "view", "controller", "separation", "concerns", "architecture"]'),
            ],
            'moderate': [
                ('How does Microsoft\'s .NET Core framework work?', 'descriptive', None, None, '[".NET", "core", "cross-platform", "runtime", "framework", "performance"]'),
                ('Explain Azure SQL Database and its features.', 'descriptive', None, None, '["azure", "SQL", "database", "cloud", "managed", "scaling", "backup"]'),
                ('What is Microsoft\'s approach to containerization with Docker?', 'descriptive', None, None, '["docker", "containers", "orchestration", "kubernetes", "microservices", "deployment"]'),
                ('How would you implement authentication with Azure Active Directory?', 'descriptive', None, None, '["azure", "active", "directory", "authentication", "OAuth", "JWT", "tokens"]'),
                ('Describe Microsoft\'s Service Fabric platform.', 'descriptive', None, None, '["service", "fabric", "microservices", "orchestration", "stateful", "stateless", "services"]'),
            ],
            'difficult': [
                ('How would you build a system like Microsoft Teams\' backend?', 'descriptive', None, None, '["teams", "chat", "real-time", "signaling", "media", "processing", "scaling"]'),
                ('Implement Microsoft\'s Azure Cosmos DB consistency models.', 'descriptive', None, None, '["cosmos", "DB", "consistency", "models", "global", "distribution", "partitioning"]'),
                ('How would you design Xbox Live\'s multiplayer gaming infrastructure?', 'descriptive', None, None, '["xbox", "live", "multiplayer", "gaming", "matchmaking", "latency", "synchronization"]'),
                ('Design Microsoft\'s Office 365 collaboration backend.', 'descriptive', None, None, '["office", "365", "collaboration", "document", "sharing", "real-time", "editing"]'),
                ('How would you implement Azure\'s auto-scaling mechanisms?', 'descriptive', None, None, '["azure", "auto-scaling", "metrics", "thresholds", "horizontal", "vertical", "scaling"]'),
            ]
        }
    }
}

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

def populate_questions():
    """Populate database with comprehensive question bank"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Check if questions already exist
        cursor.execute("SELECT COUNT(*) FROM questions")
        if cursor.fetchone()[0] > 0:
            print("Questions already exist. Skipping population.")
            return
        
        # Get company and role IDs
        cursor.execute("SELECT company_id, company_name FROM companies")
        companies = {name: id for id, name in cursor.fetchall()}
        
        cursor.execute("SELECT role_id, role_name FROM job_roles")
        roles = {name: id for id, name in cursor.fetchall()}
        
        total_questions = 0
        
        # Insert questions for each role and company
        for role_name, role_data in QUESTIONS_DATA.items():
            if role_name not in roles:
                continue
                
            role_id = roles[role_name]
            
            for company_name, company_data in role_data.items():
                if company_name not in companies:
                    continue
                    
                company_id = companies[company_name]
                
                for difficulty, questions in company_data.items():
                    for question_data in questions:
                        question_text = question_data[0]
                        question_type = question_data[1]
                        options = question_data[2]
                        correct_answer = question_data[3]
                        keywords = json.dumps(question_data[4]) if len(question_data) > 4 and question_data[4] else None
                        
                        cursor.execute(
                            """INSERT INTO questions 
                               (company_id, role_id, question_text, question_type, difficulty_level, options, correct_answer, keywords)
                               VALUES (%s, %s, %s, %s, %s, %s, %s, %s)""",
                            (company_id, role_id, question_text, question_type, difficulty, options, correct_answer, keywords)
                        )
                        total_questions += 1
        
        # Add questions for remaining roles and companies (generic ones)
        remaining_roles = ['Full Stack Developer', 'QA Tester', 'Java Developer', 'Python Developer', 'UI/UX Designer', 'DevOps Engineer', 'Data Scientist', 'Mobile Developer']
        remaining_companies = ['Meta', 'Amazon', 'Apple', 'Netflix', 'Accenture', 'Wipro', 'TCS', 'Infosys']
        
        generic_questions = {
            'easy': [
                ('What is version control?', 'mcq', '["System to track changes", "Database system", "Web server", "None"]', 'System to track changes'),
                ('Which is a popular version control system?', 'mcq', '["Git", "HTML", "CSS", "JavaScript"]', 'Git'),
                ('What does IDE stand for?', 'mcq', '["Integrated Development Environment", "Internet Development Environment", "Internal Development Environment", "None"]', 'Integrated Development Environment'),
                ('Explain the software development life cycle.', 'descriptive', None, None, '["SDLC", "planning", "analysis", "design", "implementation", "testing", "deployment"]'),
                ('What is the difference between frontend and backend development?', 'descriptive', None, None, '["frontend", "backend", "user", "interface", "server", "database", "API"]'),
            ],
            'moderate': [
                ('Explain object-oriented programming concepts.', 'descriptive', None, None, '["OOP", "class", "object", "inheritance", "polymorphism", "encapsulation", "abstraction"]'),
                ('What are design patterns and why are they useful?', 'descriptive', None, None, '["design", "patterns", "reusable", "solutions", "maintainable", "code", "best", "practices"]'),
                ('Describe agile development methodology.', 'descriptive', None, None, '["agile", "scrum", "sprints", "iterative", "collaboration", "customer", "feedback"]'),
                ('What is continuous integration and deployment?', 'descriptive', None, None, '["CI/CD", "automated", "testing", "deployment", "integration", "continuous", "delivery"]'),
                ('Explain the importance of code reviews.', 'descriptive', None, None, '["code", "review", "quality", "collaboration", "knowledge", "sharing", "bugs"]'),
            ],
            'difficult': [
                ('How would you design a scalable system architecture?', 'descriptive', None, None, '["scalable", "architecture", "load", "balancing", "microservices", "database", "sharding"]'),
                ('Explain distributed systems challenges and solutions.', 'descriptive', None, None, '["distributed", "systems", "consistency", "availability", "partition", "tolerance", "CAP"]'),
                ('How would you optimize application performance?', 'descriptive', None, None, '["performance", "optimization", "caching", "database", "indexing", "profiling", "monitoring"]'),
                ('Design a high-availability system with fault tolerance.', 'descriptive', None, None, '["high", "availability", "fault", "tolerance", "redundancy", "failover", "disaster", "recovery"]'),
                ('Implement security best practices in software development.', 'descriptive', None, None, '["security", "authentication", "authorization", "encryption", "input", "validation", "OWASP"]'),
            ]
        }
        
        # Add generic questions for remaining combinations
        for role_name in remaining_roles:
            if role_name not in roles:
                continue
                
            role_id = roles[role_name]
            
            for company_name in companies:
                company_id = companies[company_name]
                
                # Skip if we already have specific questions
                if role_name in QUESTIONS_DATA and company_name in QUESTIONS_DATA[role_name]:
                    continue
                
                for difficulty, questions in generic_questions.items():
                    for question_data in questions:
                        question_text = question_data[0]
                        question_type = question_data[1]
                        options = question_data[2]
                        correct_answer = question_data[3]
                        keywords = json.dumps(question_data[4]) if len(question_data) > 4 and question_data[4] else None
                        
                        cursor.execute(
                            """INSERT INTO questions 
                               (company_id, role_id, question_text, question_type, difficulty_level, options, correct_answer, keywords)
                               VALUES (%s, %s, %s, %s, %s, %s, %s, %s)""",
                            (company_id, role_id, question_text, question_type, difficulty, options, correct_answer, keywords)
                        )
                        total_questions += 1
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print(f"✅ Successfully populated {total_questions} questions!")
        
    except Exception as e:
        print(f"❌ Error populating questions: {e}")

if __name__ == "__main__":
    populate_questions()