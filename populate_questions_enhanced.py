import mysql.connector
import json

# Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '@Aruna123',
    'database': 'mockmate_pro'
}

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

# Comprehensive question bank with 50+ MCQs and 30+ theoretical questions per major role
ENHANCED_QUESTIONS = {
    'Frontend Developer': {
        'Google': {
            'easy': {
                'mcq': [
                    ('What is HTML?', '[\"HyperText Markup Language\", \"High Tech Modern Language\", \"Home Text Management Language\", \"Hyperlink and Text Markup Language\"]', 'HyperText Markup Language', '["html", "markup", "language", "web"]'),
                    ('Which CSS property is used to change text color?', '[\"color\", \"text-color\", \"font-color\", \"text-style\"]', 'color', '["css", "property", "color", "text"]'),
                    ('What does CSS stand for?', '[\"Cascading Style Sheets\", \"Computer Style Sheets\", \"Creative Style Sheets\", \"Colorful Style Sheets\"]', 'Cascading Style Sheets', '["css", "cascading", "style", "sheets"]'),
                    ('Which HTML tag is used for the largest heading?', '[\"<h1>\", \"<h6>\", \"<heading>\", \"<header>\"]', '<h1>', '["html", "heading", "h1", "tag"]'),
                    ('Which property is used to change the background color?', '[\"background-color\", \"bgcolor\", \"color\", \"background\"]', 'background-color', '["css", "background", "property"]'),
                    ('What is the correct HTML for creating a hyperlink?', '[\"<a href=\\\"url\\\">link</a>\", \"<link>url</link>\", \"<hyperlink>url</hyperlink>\", \"<url>link</url>\"]', '<a href=\"url\">link</a>', '["html", "hyperlink", "anchor", "tag"]'),
                    ('Which HTML attribute specifies an alternate text for an image?', '[\"alt\", \"title\", \"src\", \"href\"]', 'alt', '["html", "image", "alt", "attribute"]'),
                    ('What is the correct CSS syntax?', '[\"body {color: black;}\", \"body:color=black;\", \"{body;color:black;}\", \"body={color:black;}\"]', 'body {color: black;}', '["css", "syntax", "selector", "property"]'),
                    ('Which CSS property controls text size?', '[\"font-size\", \"text-size\", \"text-style\", \"font-style\"]', 'font-size', '["css", "font", "size", "text"]'),
                    ('What is the correct HTML for making a checkbox?', '[\"<input type=\\\"checkbox\\\">\", \"<check>\", \"<checkbox>\", \"<input type=\\\"check\\\">\"]', '<input type=\"checkbox\">', '["html", "input", "checkbox", "form"]'),
                    ('Which property is used to change font?', '[\"font-family\", \"font\", \"font-style\", \"text-font\"]', 'font-family', '["css", "font", "family", "typography"]'),
                    ('What is the correct HTML for making a text bold?', '[\"<strong>\", \"<bold>\", \"<b>\", \"Both A and C\"]', 'Both A and C', '["html", "bold", "strong", "text"]'),
                    ('Which CSS property is used to make text italic?', '[\"font-style\", \"text-style\", \"font-italic\", \"text-italic\"]', 'font-style', '["css", "italic", "font", "style"]'),
                    ('What is the correct HTML for inserting an image?', '[\"<img src=\\\"image.jpg\\\">\", \"<image src=\\\"image.jpg\\\">\", \"<img>image.jpg</img>\", \"<picture>image.jpg</picture>\"]', '<img src=\"image.jpg\">', '["html", "image", "img", "tag"]'),
                    ('Which CSS property is used to add space between elements?', '[\"margin\", \"padding\", \"spacing\", \"border\"]', 'margin', '["css", "margin", "spacing", "box-model"]'),
                    ('What does the <head> element contain?', '[\"Metadata\", \"Body content\", \"Footer\", \"Navigation\"]', 'Metadata', '["html", "head", "metadata", "document"]'),
                    ('Which CSS property is used to align text?', '[\"text-align\", \"align\", \"text-position\", \"alignment\"]', 'text-align', '["css", "text", "align", "property"]'),
                    ('What is the correct HTML for making a drop-down list?', '[\"<select>\", \"<dropdown>\", \"<list>\", \"<input type=\\\"dropdown\\\">\"]', '<select>', '["html", "select", "dropdown", "form"]'),
                    ('Which attribute is used to specify that an input field must be filled?', '[\"required\", \"mandatory\", \"validate\", \"placeholder\"]', 'required', '["html", "required", "validation", "form"]'),
                    ('What is the correct CSS selector for all <p> elements?', '[\"p\", \".p\", \"#p\", \"*p\"]', 'p', '["css", "selector", "element", "paragraph"]'),
                ],
                'descriptive': [
                    ('Explain the box model in CSS.', 'The CSS box model consists of content, padding, border, and margin. Content is the actual element, padding is space inside the border, border wraps around padding, and margin is space outside the border.', '["box", "model", "content", "padding", "border", "margin", "width", "height"]'),
                    ('What is the difference between inline and block elements?', 'Block elements start on a new line and take full width available, while inline elements do not start on a new line and only take up necessary width.', '["inline", "block", "elements", "display", "width", "line"]'),
                    ('Explain what semantic HTML is.', 'Semantic HTML uses tags that clearly describe their meaning to both browser and developer, like <header>, <article>, <footer>, making code more readable and accessible.', '["semantic", "html", "meaning", "tags", "accessibility", "readable"]'),
                    ('What are pseudo-classes in CSS?', 'Pseudo-classes are keywords added to selectors that specify a special state of the selected element, like :hover, :active, :focus, :visited.', '["pseudo", "class", "selector", "state", "hover", "active", "focus"]'),
                    ('Describe the CSS position property.', 'CSS position property specifies how an element is positioned: static (default), relative (positioned relative to normal position), absolute (positioned relative to nearest positioned ancestor), fixed (positioned relative to viewport), sticky (switches between relative and fixed).', '["position", "static", "relative", "absolute", "fixed", "sticky"]'),
                    ('What is responsive web design?', 'Responsive web design makes web pages render well on various devices and screen sizes using flexible layouts, media queries, and flexible images.', '["responsive", "design", "mobile", "desktop", "media", "queries", "flexible"]'),
                    ('Explain CSS specificity.', 'CSS specificity determines which style rules apply when multiple rules target the same element. Inline styles have highest specificity, then IDs, then classes/attributes, then elements.', '["specificity", "priority", "selector", "weight", "cascade", "inline", "id", "class"]'),
                    ('What is the DOM?', 'DOM (Document Object Model) is a programming interface for HTML documents that represents the page as a tree structure where each node is an object representing a part of the page.', '["DOM", "document", "object", "model", "tree", "structure", "nodes"]'),
                    ('Explain CSS flexbox.', 'Flexbox is a CSS layout module that provides an efficient way to layout, align, and distribute space among items in a container, even when their size is unknown or dynamic.', '["flexbox", "layout", "flex", "container", "items", "align", "justify"]'),
                    ('What are media queries?', 'Media queries are CSS techniques that allow applying different styles for different devices or screen sizes, enabling responsive design.', '["media", "queries", "responsive", "screen", "size", "breakpoint"]'),
                    ('Describe the CSS grid layout.', 'CSS Grid is a two-dimensional layout system that allows creating complex layouts with rows and columns, providing precise control over element placement.', '["grid", "layout", "rows", "columns", "two-dimensional", "template"]'),
                    ('What is cross-browser compatibility?', 'Cross-browser compatibility ensures that a website functions and appears correctly across different web browsers like Chrome, Firefox, Safari, and Edge.', '["cross-browser", "compatibility", "browsers", "consistent", "testing"]'),
                    ('Explain event bubbling in JavaScript.', 'Event bubbling is when an event starts from the target element and bubbles up through its ancestors in the DOM tree, triggering event handlers along the way.', '["event", "bubbling", "propagation", "target", "ancestor", "DOM"]'),
                    ('What is the purpose of the viewport meta tag?', 'The viewport meta tag controls how a webpage is displayed on mobile devices, setting the width and initial scale of the page.', '["viewport", "meta", "tag", "mobile", "responsive", "scale"]'),
                    ('Describe CSS animations.', 'CSS animations allow elements to gradually change from one style to another using @keyframes rule and animation properties like duration, timing, and iteration.', '["animation", "keyframes", "transition", "duration", "timing"]'),
                ]
            },
            'moderate': [
                ('What is the virtual DOM in React?', 'The virtual DOM is a lightweight copy of the actual DOM that React uses to optimize updates by comparing changes and updating only what is necessary.', '["virtual", "DOM", "react", "performance", "reconciliation", "diffing", "updates"]'),
                ('Explain event delegation in JavaScript.', 'Event delegation is a technique where a single event listener is attached to a parent element to handle events for all child elements, improving performance and handling dynamic content.', '["event", "delegation", "bubbling", "parent", "child", "performance", "dynamic"]'),
                ('How does Google\'s Material Design differ from other design systems?', 'Material Design uses principles of physical materials like depth, motion, and layering with card-based layouts, elevation shadows, and bold colors for a consistent, tactile user experience.', '["material", "design", "google", "principles", "cards", "elevation", "consistency"]'),
                ('What are Progressive Web Apps (PWAs)?', 'PWAs are web applications that use modern web technologies to deliver app-like experiences with offline capabilities, push notifications, and home screen installation.', '["PWA", "progressive", "web", "app", "service", "worker", "offline", "manifest"]'),
                ('Describe Google\'s approach to web performance optimization.', 'Google emphasizes Core Web Vitals (LCP, FID, CLS), lazy loading, code splitting, image optimization, and using Lighthouse for performance auditing.', '["performance", "optimization", "lighthouse", "core", "web", "vitals", "LCP", "FID", "CLS"]'),
                ('What is the difference between var, let, and const in JavaScript?', 'var is function-scoped and can be redeclared, let is block-scoped and can be reassigned, const is block-scoped and cannot be reassigned.', '["var", "let", "const", "scope", "hoisting", "reassign"]'),
                ('Explain closures in JavaScript.', 'A closure is a function that has access to its outer function scope even after the outer function has returned, allowing data privacy and function factories.', '["closure", "scope", "function", "lexical", "environment", "privacy"]'),
                ('What is webpack and why is it used?', 'Webpack is a module bundler that bundles JavaScript files and assets for production, handling dependencies, code splitting, and optimization.', '["webpack", "bundler", "modules", "dependencies", "optimization", "build"]'),
                ('Describe the differences between cookies, localStorage, and sessionStorage.', 'Cookies are sent with every HTTP request, localStorage persists until deleted, sessionStorage persists until tab closes. localStorage and sessionStorage have more storage space than cookies.', '["cookies", "localStorage", "sessionStorage", "storage", "persistence", "capacity"]'),
                ('What is Redux and when would you use it?', 'Redux is a state management library for JavaScript apps, useful for managing complex application state, especially when many components need to share state.', '["redux", "state", "management", "store", "actions", "reducers"]'),
            ],
            'difficult': [
                ('How would you implement Google\'s search autocomplete feature?', 'Implement debounced input handling, use a trie data structure for efficient prefix searching, cache results, implement API request cancellation for outdated queries, rank results by popularity, and optimize rendering for large result sets.', '["autocomplete", "debounce", "trie", "search", "optimization", "caching", "ranking"]'),
                ('Explain Google\'s AMP (Accelerated Mobile Pages) technology.', 'AMP is a framework that restricts HTML/CSS/JS to create fast-loading mobile pages, uses AMP cache for instant loading, enforces performance best practices, and prioritizes speed over features.', '["AMP", "accelerated", "mobile", "pages", "performance", "fast", "cache", "constraints"]'),
                ('How would you optimize a web application for Google\'s Core Web Vitals?', 'Optimize LCP by improving server response, using CDN, optimizing images, lazy loading; improve FID by minimizing JavaScript, code splitting, using web workers; reduce CLS by setting dimensions for images/videos, avoiding dynamic content insertion.', '["core", "web", "vitals", "LCP", "FID", "CLS", "performance", "optimization", "metrics"]'),
                ('Design a component library following Google\'s Material Design principles.', 'Create reusable components with consistent elevation, motion, color schemes, typography; implement theming system, ensure accessibility, provide comprehensive documentation, use TypeScript for type safety, include unit tests.', '["component", "library", "material", "design", "reusable", "theming", "accessibility"]'),
                ('How would you implement real-time collaboration like Google Docs?', 'Use WebSockets for real-time communication, implement Operational Transformation or CRDTs for conflict resolution, use diff algorithms for efficient updates, handle network latency, implement presence awareness, and maintain document history.', '["real-time", "collaboration", "websockets", "operational", "transform", "CRDT", "conflict", "resolution"]'),
            ]
        }
    },
    'Backend Developer': {
        'Google': {
            'easy': {
                'mcq': [
                    ('What is an API?', '[\"Application Programming Interface\", \"Advanced Programming Interface\", \"Automatic Programming Interface\", \"Applied Program Integration\"]', 'Application Programming Interface', '["API", "interface", "application", "programming"]'),
                    ('Which HTTP method is used to retrieve data?', '[\"GET\", \"POST\", \"PUT\", \"DELETE\"]', 'GET', '["HTTP", "GET", "retrieve", "request"]'),
                    ('What does SQL stand for?', '[\"Structured Query Language\", \"Simple Query Language\", \"Standard Query Language\", \"System Query Language\"]', 'Structured Query Language', '["SQL", "structured", "query", "language"]'),
                    ('Which status code indicates success?', '[\"200\", \"404\", \"500\", \"301\"]', '200', '["HTTP", "status", "code", "success"]'),
                    ('What is a database?', '[\"Data storage system\", \"Programming language\", \"Web server\", \"Operating system\"]', 'Data storage system', '["database", "data", "storage", "system"]'),
                    ('Which is a relational database?', '[\"MySQL\", \"MongoDB\", \"Redis\", \"Cassandra\"]', 'MySQL', '["database", "relational", "SQL", "MySQL"]'),
                    ('What does CRUD stand for?', '[\"Create Read Update Delete\", \"Create Retrieve Update Delete\", \"Create Read Upload Delete\", \"Copy Read Update Delete\"]', 'Create Read Update Delete', '["CRUD", "operations", "database"]'),
                    ('Which protocol is used for web APIs?', '[\"HTTP\", \"FTP\", \"SMTP\", \"POP3\"]', 'HTTP', '["HTTP", "protocol", "API", "web"]'),
                    ('What is JSON?', '[\"JavaScript Object Notation\", \"Java Standard Object Notation\", \"JavaScript Oriented Notation\", \"Java Serialized Object Notation\"]', 'JavaScript Object Notation', '["JSON", "format", "data", "notation"]'),
                    ('Which status code indicates "Not Found"?', '[\"404\", \"200\", \"500\", \"403\"]', '404', '["HTTP", "status", "404", "not found"]'),
                    ('What is REST?', '[\"Representational State Transfer\", \"Remote State Transfer\", \"Representational System Transfer\", \"Remote Service Transfer\"]', 'Representational State Transfer', '["REST", "API", "architecture", "stateless"]'),
                    ('Which HTTP method is used to create a resource?', '[\"POST\", \"GET\", \"PUT\", \"DELETE\"]', 'POST', '["HTTP", "POST", "create", "resource"]'),
                    ('What is a primary key?', '[\"Unique identifier for a record\", \"Foreign key reference\", \"Index for faster queries\", \"Database password\"]', 'Unique identifier for a record', '["primary", "key", "unique", "identifier"]'),
                    ('Which is a NoSQL database?', '[\"MongoDB\", \"PostgreSQL\", \"MySQL\", \"Oracle\"]', 'MongoDB', '["NoSQL", "database", "MongoDB", "document"]'),
                    ('What does ORM stand for?', '[\"Object-Relational Mapping\", \"Object Resource Management\", \"Operational Resource Mapping\", \"Object Retrieval Method\"]', 'Object-Relational Mapping', '["ORM", "object", "relational", "mapping"]'),
                    ('Which status code indicates server error?', '[\"500\", \"200\", \"404\", \"301\"]', '500', '["HTTP", "status", "500", "server error"]'),
                    ('What is a foreign key?', '[\"Reference to primary key in another table\", \"Secondary unique identifier\", \"Index column\", \"Encrypted key\"]', 'Reference to primary key in another table', '["foreign", "key", "reference", "relationship"]'),
                    ('Which HTTP method is idempotent?', '[\"GET\", \"POST\", \"PATCH\", \"None\"]', 'GET', '["HTTP", "idempotent", "GET", "method"]'),
                    ('What is middleware?', '[\"Software between OS and applications\", \"Database layer\", \"Frontend framework\", \"Testing tool\"]', 'Software between OS and applications', '["middleware", "software", "layer", "processing"]'),
                    ('Which port is default for HTTP?', '[\"80\", \"443\", \"8080\", \"3000\"]', '80', '["HTTP", "port", "80", "default"]'),
                ],
                'descriptive': [
                    ('Explain what RESTful APIs are.', 'RESTful APIs are web services that follow REST architectural principles, using HTTP methods (GET, POST, PUT, DELETE) to perform CRUD operations on resources identified by URLs, with stateless communication.', '["REST", "API", "stateless", "HTTP", "methods", "resources", "CRUD"]'),
                    ('What is database normalization?', 'Database normalization is organizing data to reduce redundancy and improve data integrity by dividing tables and defining relationships between them through normal forms (1NF, 2NF, 3NF).', '["normalization", "redundancy", "integrity", "tables", "relationships", "normal forms"]'),
                    ('Describe SQL JOINs and their types.', 'SQL JOINs combine rows from two or more tables. INNER JOIN returns matching rows, LEFT JOIN returns all left rows with matches, RIGHT JOIN returns all right rows with matches, FULL JOIN returns all rows from both tables.', '["JOIN", "INNER", "LEFT", "RIGHT", "FULL", "SQL", "tables"]'),
                    ('What is the difference between authentication and authorization?', 'Authentication verifies who a user is (login credentials), while authorization determines what resources the authenticated user can access (permissions).', '["authentication", "authorization", "identity", "permissions", "access", "security"]'),
                    ('Explain what indexing is in databases.', 'Indexing creates a data structure to improve data retrieval speed in databases at the cost of additional storage and slower writes. It works like a book index, allowing quick lookups.', '["index", "database", "performance", "query", "optimization", "retrieval"]'),
                    ('What are transactions in databases?', 'A transaction is a sequence of database operations that are treated as a single unit, following ACID properties (Atomicity, Consistency, Isolation, Durability) to ensure data integrity.', '["transaction", "ACID", "atomicity", "consistency", "isolation", "durability"]'),
                    ('Describe the MVC architecture pattern.', 'MVC separates application into Model (data), View (presentation), and Controller (logic). Model manages data, View displays data, Controller handles user input and updates Model/View.', '["MVC", "model", "view", "controller", "separation", "architecture", "pattern"]'),
                    ('What is caching and why is it important?', 'Caching stores frequently accessed data in fast-access memory to reduce database queries and improve response time. It is crucial for performance and scalability.', '["caching", "performance", "memory", "speed", "optimization", "database"]'),
                    ('Explain the difference between SQL and NoSQL databases.', 'SQL databases are relational with fixed schema, ACID compliance, and use SQL queries. NoSQL databases are non-relational, schema-flexible, and optimized for specific use cases like documents, key-value, or graphs.', '["SQL", "NoSQL", "relational", "schema", "scalability", "flexibility"]'),
                    ('What is an API gateway?', 'An API gateway is a server that acts as an entry point for all client requests, handling routing, authentication, rate limiting, load balancing, and request/response transformation.', '["API", "gateway", "routing", "authentication", "load balancing", "microservices"]'),
                    ('Describe microservices architecture.', 'Microservices architecture structures an application as a collection of loosely coupled services, each running independently and communicating via APIs, enabling scalability and independent deployment.', '["microservices", "architecture", "services", "independent", "scalability", "distributed"]'),
                    ('What is connection pooling?', 'Connection pooling maintains a cache of database connections that can be reused, reducing the overhead of creating new connections and improving application performance.', '["connection", "pooling", "database", "reuse", "performance", "optimization"]'),
                    ('Explain webhooks.', 'Webhooks are HTTP callbacks that allow applications to send real-time data to other applications when specific events occur, enabling event-driven architecture.', '["webhooks", "callback", "HTTP", "event", "real-time", "integration"]'),
                    ('What is rate limiting?', 'Rate limiting restricts the number of requests a user can make to an API within a time period, preventing abuse, ensuring fair usage, and protecting server resources.', '["rate", "limiting", "throttling", "API", "requests", "protection"]'),
                    ('Describe session management in web applications.', 'Session management tracks user state across multiple requests using session IDs stored in cookies or tokens, maintaining user authentication and personalized data during their visit.', '["session", "management", "state", "cookies", "authentication", "tracking"]'),
                ]
            },
            'moderate': [
                ('How does Google\'s App Engine work?', 'App Engine is a fully managed PaaS that automatically handles infrastructure, scaling, load balancing, and deployment, allowing developers to focus on code while Google manages servers.', '["app", "engine", "PaaS", "scaling", "managed", "deployment", "infrastructure"]'),
                ('Explain Google Cloud Functions and serverless computing.', 'Cloud Functions are event-driven, serverless functions that automatically scale, only charge for execution time, and integrate with other Google services without managing servers.', '["cloud", "functions", "serverless", "event", "driven", "scaling", "FaaS"]'),
                ('What is Google\'s approach to microservices architecture?', 'Google uses containers with Kubernetes for orchestration, service mesh (Istio) for communication, Cloud Run for serverless containers, and Anthos for hybrid cloud deployments.', '["microservices", "kubernetes", "containers", "istio", "service mesh", "orchestration"]'),
                ('How would you implement Google\'s BigQuery for data analysis?', 'BigQuery is a serverless data warehouse that uses SQL for petabyte-scale analytics, with columnar storage, automatic scaling, and machine learning integration for fast querying.', '["bigquery", "data", "warehouse", "SQL", "analytics", "serverless", "petabyte"]'),
                ('Describe Google\'s Cloud Spanner database.', 'Cloud Spanner is a globally distributed, horizontally scalable database that provides ACID transactions and SQL semantics while maintaining high availability across regions.', '["spanner", "distributed", "global", "ACID", "scalable", "consistency", "SQL"]'),
            ],
            'difficult': [
                ('How would you design Google Search\'s indexing system?', 'Use distributed crawlers for web scraping, implement inverted index for keyword lookups, use sharding for horizontal scaling, apply PageRank algorithm for ranking, cache frequently accessed results, and use Bigtable for storage.', '["search", "indexing", "crawling", "distributed", "inverted index", "PageRank", "sharding"]'),
                ('Implement Google\'s MapReduce programming model.', 'MapReduce processes large datasets by dividing work into map (transform) and reduce (aggregate) phases, running parallel on distributed clusters with fault tolerance and data locality optimization.', '["mapreduce", "distributed", "parallel", "map", "reduce", "fault tolerance", "big data"]'),
                ('How would you build a system like Google Drive\'s file storage?', 'Use distributed file system with chunking, implement versioning with delta encoding, use metadata database for file information, replicate across data centers, implement conflict resolution for concurrent edits, and use CDN for delivery.', '["drive", "distributed", "storage", "chunking", "versioning", "replication", "conflict resolution"]'),
                ('Design Google\'s advertising auction system.', 'Implement real-time bidding with generalized second-price auction, use machine learning for ad targeting and CTR prediction, handle billions of queries per day, optimize for revenue while maintaining quality scores.', '["advertising", "auction", "real-time", "bidding", "targeting", "revenue", "scalability"]'),
                ('How would you implement Google\'s load balancing at scale?', 'Use global load balancing with anycast routing, implement health checks, use consistent hashing for session affinity, apply rate limiting, implement circuit breakers, and use autoscaling based on metrics.', '["load", "balancing", "distributed", "health checks", "anycast", "autoscaling", "fault tolerance"]'),
            ]
        }
    },
    'Python Developer': {
        'Google': {
            'easy': {
                'mcq': [
                    ('What is Python?', '[\"High-level programming language\", \"Low-level language\", \"Markup language\", \"Database\"]', 'High-level programming language', '["python", "programming", "language", "high-level"]'),
                    ('Which keyword is used to define a function in Python?', '[\"def\", \"function\", \"func\", \"define\"]', 'def', '["python", "function", "def", "keyword"]'),
                    ('What is the output of print(2 ** 3)?', '[\"8\", \"6\", \"9\", \"Error\"]', '8', '["python", "exponent", "operator", "output"]'),
                    ('Which data type is mutable in Python?', '[\"List\", \"Tuple\", \"String\", \"Integer\"]', 'List', '["python", "mutable", "list", "data type"]'),
                    ('What is PIP?', '[\"Package installer for Python\", \"Python Integrated Platform\", \"Python Installation Program\", \"Package Integration Platform\"]', 'Package installer for Python', '["pip", "package", "installer", "python"]'),
                    ('Which symbol is used for comments in Python?', '[\"#\", \"//\", \"/*\", \"--\"]', '#', '["python", "comment", "symbol", "syntax"]'),
                    ('What is the correct way to create a dictionary?', '["{\'key\': \'value\'}", "[\'key\', \'value\']", "(\'key\', \'value\')", "<\'key\': \'value\'>"]', "{'key': 'value'}", '["python", "dictionary", "syntax", "data structure"]'),
                    ('Which loop is used to iterate over a sequence?', '[\"for\", \"while\", \"do-while\", \"loop\"]', 'for', '["python", "loop", "for", "iteration"]'),
                    ('What does len() function do?', '[\"Returns length of object\", \"Creates list\", \"Converts to string\", \"Sorts items\"]', 'Returns length of object', '["python", "len", "function", "length"]'),
                    ('Which operator is used for floor division in Python?', '[\"//\", \"/\", \"%\", \"**\"]', '//', '["python", "operator", "floor division", "arithmetic"]'),
                    ('What is the file extension for Python files?', '[\".py\", \".python\", \".pt\", \".pyt\"]', '.py', '["python", "file", "extension"]'),
                    ('Which keyword is used to handle exceptions?', '[\"try\", \"catch\", \"exception\", \"error\"]', 'try', '["python", "exception", "try", "error handling"]'),
                    ('What does the append() method do?', '[\"Adds element to end of list\", \"Removes element\", \"Sorts list\", \"Reverses list\"]', 'Adds element to end of list', '["python", "append", "list", "method"]'),
                    ('Which function reads input from user?', '[\"input()\", \"read()\", \"scan()\", \"get()\"]', 'input()', '["python", "input", "function", "user"]'),
                    ('What is the result of bool(0)?', '[\"False\", \"True\", \"0\", \"None\"]', 'False', '["python", "bool", "boolean", "conversion"]'),
                    ('Which keyword creates a class?', '[\"class\", \"def\", \"object\", \"create\"]', 'class', '["python", "class", "OOP", "keyword"]'),
                    ('What does the range() function return?', '[\"Sequence of numbers\", \"List\", \"String\", \"Dictionary\"]', 'Sequence of numbers', '["python", "range", "function", "sequence"]'),
                    ('Which method converts string to lowercase?', '[\"lower()\", \"lowercase()\", \"toLower()\", \"downcase()\"]', 'lower()', '["python", "string", "lower", "method"]'),
                    ('What is None in Python?', '[\"Null value\", \"Zero\", \"Empty string\", \"False\"]', 'Null value', '["python", "None", "null", "value"]'),
                    ('Which keyword imports modules?', '[\"import\", \"include\", \"require\", \"use\"]', 'import', '["python", "import", "module", "keyword"]'),
                ],
                'descriptive': [
                    ('Explain the difference between list and tuple in Python.', 'Lists are mutable, can be modified after creation, use square brackets. Tuples are immutable, cannot be changed after creation, use parentheses, and are faster and memory-efficient.', '["list", "tuple", "mutable", "immutable", "difference", "data structure"]'),
                    ('What are Python decorators?', 'Decorators are functions that modify the behavior of other functions or methods without changing their source code, using the @decorator_name syntax.', '["decorator", "function", "wrapper", "modify", "behavior", "syntax"]'),
                    ('Explain list comprehension in Python.', 'List comprehension provides a concise way to create lists by iterating over an iterable and optionally applying conditions, written as [expression for item in iterable if condition].', '["list", "comprehension", "concise", "iteration", "expression", "syntax"]'),
                    ('What is the difference between __init__ and __new__?', '__new__ creates the instance (constructor), while __init__ initializes the instance (initializer). __new__ is called before __init__ and returns the instance.', '["__init__", "__new__", "constructor", "initializer", "instance", "difference"]'),
                    ('Describe Python\'s GIL (Global Interpreter Lock).', 'GIL is a mutex that protects access to Python objects, preventing multiple threads from executing Python bytecode simultaneously, affecting multi-threaded CPU-bound programs.', '["GIL", "global", "interpreter", "lock", "threading", "mutex", "concurrency"]'),
                    ('What are generators in Python?', 'Generators are functions that yield values one at a time using the yield keyword, creating iterators that are memory-efficient for large datasets.', '["generator", "yield", "iterator", "memory", "efficient", "lazy evaluation"]'),
                    ('Explain the difference between deep copy and shallow copy.', 'Shallow copy creates a new object but references the same nested objects. Deep copy creates a new object and recursively copies all nested objects.', '["copy", "deep", "shallow", "reference", "nested", "objects"]'),
                    ('What is monkey patching in Python?', 'Monkey patching is dynamically modifying a class or module at runtime to change or extend behavior without altering the original source code.', '["monkey", "patching", "dynamic", "runtime", "modify", "behavior"]'),
                    ('Describe Python\'s *args and **kwargs.', '*args allows passing variable number of positional arguments, **kwargs allows passing variable number of keyword arguments to a function.', '["args", "kwargs", "arguments", "variable", "positional", "keyword"]'),
                    ('What is the difference between Python 2 and Python 3?', 'Python 3 has print as function, better Unicode support, integer division returns float, uses range instead of xrange, and is not backward compatible with Python 2.', '["python2", "python3", "difference", "version", "compatibility", "changes"]'),
                    ('Explain context managers and the with statement.', 'Context managers manage resources like files using the with statement, ensuring proper acquisition and release through __enter__ and __exit__ methods.', '["context", "manager", "with", "resources", "__enter__", "__exit__"]'),
                    ('What are lambda functions?', 'Lambda functions are anonymous, single-expression functions defined using the lambda keyword, useful for short operations passed as arguments.', '["lambda", "anonymous", "function", "expression", "short"]'),
                    ('Describe Python\'s method resolution order (MRO).', 'MRO determines the order in which base classes are searched when looking for a method in multiple inheritance, following C3 linearization algorithm.', '["MRO", "method", "resolution", "order", "inheritance", "multiple", "C3"]'),
                    ('What is the difference between module and package?', 'A module is a single Python file, while a package is a directory containing multiple modules and an __init__.py file.', '["module", "package", "file", "directory", "__init__", "organization"]'),
                    ('Explain Python\'s garbage collection.', 'Python uses reference counting as primary mechanism and cyclic garbage collector for circular references, automatically freeing memory when objects are no longer needed.', '["garbage", "collection", "memory", "reference", "counting", "automatic"]'),
                ]
            },
            'moderate': [
                ('How do asyncio and async/await work in Python?', 'asyncio is a library for asynchronous programming using async/await syntax, enabling concurrent execution of I/O-bound tasks without threading, using event loops.', '["asyncio", "async", "await", "asynchronous", "concurrent", "event loop"]'),
                ('Explain Python\'s metaclasses.', 'Metaclasses are classes of classes that define how classes behave, created using the type keyword or metaclass parameter, allowing customization of class creation.', '["metaclass", "type", "class", "creation", "behavior", "customization"]'),
                ('What are Python descriptors?', 'Descriptors are objects that define how attributes are accessed using __get__, __set__, and __delete__ methods, implementing properties and method binding.', '["descriptor", "attribute", "__get__", "__set__", "__delete__", "property"]'),
                ('Describe multiprocessing vs multithreading in Python.', 'Multiprocessing uses separate processes bypassing GIL for true parallelism on multiple cores, while multithreading uses threads within a process, limited by GIL for CPU-bound tasks.', '["multiprocessing", "multithreading", "GIL", "parallel", "concurrent", "processes"]'),
                ('What is the purpose of __slots__ in Python?', '__slots__ defines a fixed set of attributes for a class, reducing memory usage by preventing dynamic attribute assignment and __dict__ creation.', '["__slots__", "memory", "optimization", "attributes", "fixed", "__dict__"]'),
            ],
            'difficult': [
                ('How would you optimize Python code for performance?', 'Use profiling tools (cProfile), optimize algorithms, use built-in functions, leverage list comprehensions, implement caching with functools.lru_cache, use NumPy for numerical operations, consider Cython or PyPy for speed-critical code.', '["optimization", "performance", "profiling", "caching", "algorithms", "NumPy", "Cython"]'),
                ('Explain how to implement a custom iterator and iterable in Python.', 'Implement __iter__ method returning self for iterator, __next__ method to return next value or raise StopIteration. For iterable, implement __iter__ returning an iterator object.', '["iterator", "iterable", "__iter__", "__next__", "StopIteration", "protocol"]'),
                ('How would you design a thread-safe singleton in Python?', 'Use threading.Lock to ensure thread safety, implement __new__ method to check instance existence, use double-checked locking pattern, or use module-level variable for simplicity.', '["singleton", "thread-safe", "lock", "design pattern", "concurrency", "__new__"]'),
                ('Describe how to implement a custom context manager.', 'Define __enter__ method to set up resources returning self or resource, __exit__ method to clean up accepting exception info, or use contextlib.contextmanager decorator with yield.', '["context", "manager", "__enter__", "__exit__", "contextlib", "decorator", "resources"]'),
                ('How would you implement a distributed task queue in Python?', 'Use Celery with message broker (Redis/RabbitMQ), define tasks as functions with @task decorator, implement workers for task execution, use result backend for storing results, handle retries and error handling.', '["distributed", "task", "queue", "Celery", "async", "worker", "broker"]'),
            ]
        }
    }
}

def populate_enhanced_questions():
    """Populate database with comprehensive question bank"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Get company and role IDs
        cursor.execute("SELECT company_id, company_name FROM companies")
        companies = {name: id for id, name in cursor.fetchall()}
        
        cursor.execute("SELECT role_id, role_name FROM job_roles")
        roles = {name: id for id, name in cursor.fetchall()}
        
        total_questions = 0
        
        # Insert questions for each role, company, and difficulty
        for role_name, role_data in ENHANCED_QUESTIONS.items():
            if role_name not in roles:
                print(f"Warning: Role '{role_name}' not found in database")
                continue
                
            role_id = roles[role_name]
            
            for company_name, company_data in role_data.items():
                if company_name not in companies:
                    print(f"Warning: Company '{company_name}' not found in database")
                    continue
                    
                company_id = companies[company_name]
                
                for difficulty, difficulty_data in company_data.items():
                    # Handle both dict (with mcq/descriptive split) and list formats
                    if isinstance(difficulty_data, dict):
                        # MCQ questions
                        if 'mcq' in difficulty_data:
                            for q_data in difficulty_data['mcq']:
                                question_text, options, correct_answer, keywords = q_data
                                
                                cursor.execute(
                                    """INSERT INTO questions 
                                       (company_id, role_id, question_text, question_type, difficulty_level, 
                                        options, correct_answer, keywords, category_tags)
                                       VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                                    (company_id, role_id, question_text, 'mcq', difficulty, 
                                     options, correct_answer, keywords, keywords)
                                )
                                total_questions += 1
                        
                        # Descriptive/Theoretical questions
                        if 'descriptive' in difficulty_data:
                            for q_data in difficulty_data['descriptive']:
                                question_text, reference_answer, keywords = q_data
                                
                                cursor.execute(
                                    """INSERT INTO questions 
                                       (company_id, role_id, question_text, question_type, difficulty_level, 
                                        options, correct_answer, keywords, category_tags)
                                       VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                                    (company_id, role_id, question_text, 'descriptive', difficulty, 
                                     None, reference_answer, keywords, keywords)
                                )
                                total_questions += 1
                    else:
                        # Legacy list format
                        for question_data in difficulty_data:
                            question_text = question_data[0]
                            question_type = question_data[1]
                            options = question_data[2]
                            correct_answer = question_data[3]
                            keywords = json.dumps(question_data[4]) if len(question_data) > 4 and question_data[4] else None
                            
                            cursor.execute(
                                """INSERT INTO questions 
                                   (company_id, role_id, question_text, question_type, difficulty_level, 
                                    options, correct_answer, keywords, category_tags)
                                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)""",
                                (company_id, role_id, question_text, question_type, difficulty, 
                                 options, correct_answer, keywords, keywords)
                            )
                            total_questions += 1
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print(f"✅ Successfully populated {total_questions} enhanced questions!")
        return total_questions
        
    except Exception as e:
        print(f"❌ Error populating enhanced questions: {e}")
        import traceback
        traceback.print_exc()
        return 0

def clear_existing_questions():
    """Clear existing questions from database"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Delete existing questions
        cursor.execute("DELETE FROM user_responses")
        cursor.execute("DELETE FROM questions")
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print("✅ Existing questions cleared successfully")
        
    except Exception as e:
        print(f"❌ Error clearing questions: {e}")

if __name__ == "__main__":
    import sys
    
    print("🚀 Enhanced Question Population Script")
    print("=" * 50)
    
    if len(sys.argv) > 1 and sys.argv[1] == "--clear":
        print("⚠️  Clearing existing questions...")
        clear_existing_questions()
    
    print("📝 Populating enhanced questions...")
    count = populate_enhanced_questions()
    
    if count > 0:
        print(f"\n✅ Successfully added {count} questions!")
        print("=" * 50)
    else:
        print("\n❌ Failed to populate questions")
        sys.exit(1)
