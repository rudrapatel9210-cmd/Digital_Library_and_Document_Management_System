"""
Sample data for Digital Library & Document Management System.
Contains realistic records for books, digital documents, members,
initial issued books, reservations, and library category connections.

Student: PATEL RUDRAKUMAR BRIJESHBHAI (ADT26COMM0728)
Course: Data Structures and Algorithms Mini Project
"""

# ==============================================================================
# 1. BOOKS CATALOGUE (List of at least 20 books across diverse categories)
# ==============================================================================
books = [
    {
        "id": 101,
        "title": "Introduction to Algorithms",
        "author": "Thomas H. Cormen",
        "category": "Computer Science",
        "isbn": "978-0262033848",
        "year": 2009,
        "pages": 1312,
        "rack": "CS-01-A",
        "status": "Available"
    },
    {
        "id": 102,
        "title": "Clean Code: A Handbook of Agile Software Craftsmanship",
        "author": "Robert C. Martin",
        "category": "Computer Science",
        "isbn": "978-0132350884",
        "year": 2008,
        "pages": 464,
        "rack": "CS-01-B",
        "status": "Issued"
    },
    {
        "id": 103,
        "title": "Design Patterns: Elements of Reusable Object-Oriented Software",
        "author": "Erich Gamma",
        "category": "Computer Science",
        "isbn": "978-0201633610",
        "year": 1994,
        "pages": 395,
        "rack": "CS-02-A",
        "status": "Available"
    },
    {
        "id": 104,
        "title": "Artificial Intelligence: A Modern Approach",
        "author": "Stuart Russell",
        "category": "Data Science",
        "isbn": "978-0136042594",
        "year": 2020,
        "pages": 1152,
        "rack": "DS-01-A",
        "status": "Issued"
    },
    {
        "id": 105,
        "title": "Python Data Science Handbook",
        "author": "Jake VanderPlas",
        "category": "Data Science",
        "isbn": "978-1491912058",
        "year": 2016,
        "pages": 548,
        "rack": "DS-01-B",
        "status": "Available"
    },
    {
        "id": 106,
        "title": "Deep Learning",
        "author": "Ian Goodfellow",
        "category": "Data Science",
        "isbn": "978-0262035613",
        "year": 2016,
        "pages": 800,
        "rack": "DS-02-A",
        "status": "Available"
    },
    {
        "id": 107,
        "title": "Discrete Mathematics and Its Applications",
        "author": "Kenneth H. Rosen",
        "category": "Mathematics",
        "isbn": "978-0073383095",
        "year": 2018,
        "pages": 1120,
        "rack": "MA-01-A",
        "status": "Available"
    },
    {
        "id": 108,
        "title": "Linear Algebra and Its Applications",
        "author": "Gilbert Strang",
        "category": "Mathematics",
        "isbn": "978-0030105678",
        "year": 2006,
        "pages": 500,
        "rack": "MA-01-B",
        "status": "Available"
    },
    {
        "id": 109,
        "title": "Calculus: Early Transcendentals",
        "author": "James Stewart",
        "category": "Mathematics",
        "isbn": "978-1285741550",
        "year": 2015,
        "pages": 1368,
        "rack": "MA-02-A",
        "status": "Available"
    },
    {
        "id": 110,
        "title": "Principles of Corporate Finance",
        "author": "Richard A. Brealey",
        "category": "Business",
        "isbn": "978-1260013900",
        "year": 2019,
        "pages": 1024,
        "rack": "BU-01-A",
        "status": "Available"
    },
    {
        "id": 111,
        "title": "Marketing Management",
        "author": "Philip Kotler",
        "category": "Business",
        "isbn": "978-0133856460",
        "year": 2015,
        "pages": 832,
        "rack": "BU-01-B",
        "status": "Issued"
    },
    {
        "id": 112,
        "title": "The Lean Startup",
        "author": "Eric Ries",
        "category": "Business",
        "isbn": "978-0307887894",
        "year": 2011,
        "pages": 336,
        "rack": "BU-02-A",
        "status": "Available"
    },
    {
        "id": 113,
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "category": "Literature",
        "isbn": "978-0060935467",
        "year": 1960,
        "pages": 336,
        "rack": "LT-01-A",
        "status": "Available"
    },
    {
        "id": 114,
        "title": "1984",
        "author": "George Orwell",
        "category": "Literature",
        "isbn": "978-0451524935",
        "year": 1949,
        "pages": 328,
        "rack": "LT-01-B",
        "status": "Available"
    },
    {
        "id": 115,
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "category": "Literature",
        "isbn": "978-0743273565",
        "year": 1925,
        "pages": 180,
        "rack": "LT-02-A",
        "status": "Available"
    },
    {
        "id": 116,
        "title": "Modern Control Engineering",
        "author": "Katsuhiko Ogata",
        "category": "Engineering",
        "isbn": "978-0136156734",
        "year": 2010,
        "pages": 912,
        "rack": "EN-01-A",
        "status": "Available"
    },
    {
        "id": 117,
        "title": "Digital Logic and Computer Design",
        "author": "M. Morris Mano",
        "category": "Engineering",
        "isbn": "978-0132145107",
        "year": 1979,
        "pages": 612,
        "rack": "EN-01-B",
        "status": "Available"
    },
    {
        "id": 118,
        "title": "Electric Machinery Fundamentals",
        "author": "Stephen J. Chapman",
        "category": "Engineering",
        "isbn": "978-0073529547",
        "year": 2011,
        "pages": 704,
        "rack": "EN-02-A",
        "status": "Available"
    },
    {
        "id": 119,
        "title": "Database System Concepts",
        "author": "Abraham Silberschatz",
        "category": "Computer Science",
        "isbn": "978-0073523323",
        "year": 2019,
        "pages": 1376,
        "rack": "CS-03-A",
        "status": "Available"
    },
    {
        "id": 120,
        "title": "Computer Networks",
        "author": "Andrew S. Tanenbaum",
        "category": "Computer Science",
        "isbn": "978-0132126953",
        "year": 2010,
        "pages": 960,
        "rack": "CS-03-B",
        "status": "Available"
    },
    {
        "id": 121,
        "title": "Operating System Concepts",
        "author": "Peter B. Galvin",
        "category": "Computer Science",
        "isbn": "978-1119800361",
        "year": 2021,
        "pages": 1040,
        "rack": "CS-04-A",
        "status": "Available"
    },
    {
        "id": 122,
        "title": "Hands-On Machine Learning with Scikit-Learn and TensorFlow",
        "author": "Aurelien Geron",
        "category": "Data Science",
        "isbn": "978-1492032649",
        "year": 2019,
        "pages": 856,
        "rack": "DS-03-A",
        "status": "Available"
    }
]

# ==============================================================================
# 2. DIGITAL DOCUMENTS (At least 10 digital documents with local path references)
# ==============================================================================
documents = [
    {
        "id": 501,
        "title": "Data Structures in Python: Lecture Notes and Lab Manual",
        "category": "Computer Science",
        "author": "Prof. R. K. Sharma",
        "file_path": "docs/cs/data_structures_notes.pdf",
        "format": "PDF",
        "size_mb": 4.5,
        "upload_date": "2026-01-10",
        "description": "Comprehensive semester lecture notes covering stacks, queues, trees, and graphs."
    },
    {
        "id": 502,
        "title": "Introduction to Machine Learning Algorithms: Research Survey",
        "category": "Data Science",
        "author": "Dr. Sunita Rao",
        "file_path": "docs/ds/ml_algorithms_survey.pdf",
        "format": "PDF",
        "size_mb": 6.2,
        "upload_date": "2026-01-15",
        "description": "Comparative study of supervised and unsupervised learning algorithms with benchmarks."
    },
    {
        "id": 503,
        "title": "Linear Algebra Formula Sheet & Problem Sets",
        "category": "Mathematics",
        "author": "Department of Mathematics",
        "file_path": "docs/math/linear_algebra_formulas.pdf",
        "format": "PDF",
        "size_mb": 2.1,
        "upload_date": "2026-01-20",
        "description": "Quick reference cheat-sheet for matrix operations, eigenvalues, and vectors."
    },
    {
        "id": 504,
        "title": "Startup Financial Modeling Template",
        "category": "Business",
        "author": "Prof. Arvind Mehta",
        "file_path": "docs/business/financial_model.xlsx",
        "format": "XLSX",
        "size_mb": 1.8,
        "upload_date": "2026-01-25",
        "description": "Practical Excel spreadsheet for venture budgeting and cash flow projections."
    },
    {
        "id": 505,
        "title": "Classic World Literature Anthology: Critical Essays",
        "category": "Literature",
        "author": "Dr. Eleanor Vance",
        "file_path": "docs/lit/world_lit_essays.pdf",
        "format": "PDF",
        "size_mb": 3.4,
        "upload_date": "2026-02-01",
        "description": "Collection of peer-reviewed essays examining twentieth-century dystopian literature."
    },
    {
        "id": 506,
        "title": "Microcontroller Architecture and Embedded Systems Lab Guide",
        "category": "Engineering",
        "author": "Prof. T. N. Krishnan",
        "file_path": "docs/engg/embedded_systems_lab.pdf",
        "format": "PDF",
        "size_mb": 8.0,
        "upload_date": "2026-02-05",
        "description": "Hardware interfacing experiments with ARM Cortex and Arduino microcontrollers."
    },
    {
        "id": 507,
        "title": "Relational Database Design Guidelines and Normalization",
        "category": "Computer Science",
        "author": "Dr. Amit Roy",
        "file_path": "docs/cs/dbms_normalization.pdf",
        "format": "PDF",
        "size_mb": 3.1,
        "upload_date": "2026-02-10",
        "description": "Step-by-step tutorial on 1NF, 2NF, 3NF, and BCNF relational normalization."
    },
    {
        "id": 508,
        "title": "Deep Neural Network Optimization Techniques",
        "category": "Data Science",
        "author": "Priya Nair",
        "file_path": "docs/ds/dnn_optimization.pdf",
        "format": "PDF",
        "size_mb": 5.4,
        "upload_date": "2026-02-12",
        "description": "Exploration of Adam, RMSprop, learning rate schedules, and gradient clipping."
    },
    {
        "id": 509,
        "title": "Numerical Analysis and Differential Equations Workshop Notes",
        "category": "Mathematics",
        "author": "Prof. K. Swaminathan",
        "file_path": "docs/math/numerical_analysis.pdf",
        "format": "PDF",
        "size_mb": 4.0,
        "upload_date": "2026-02-18",
        "description": "Methods of Runge-Kutta, Newton-Raphson, and numerical finite differences."
    },
    {
        "id": 510,
        "title": "Corporate Governance and Business Ethics Handbook",
        "category": "Business",
        "author": "Dean S. K. Gupta",
        "file_path": "docs/business/governance_handbook.pdf",
        "format": "PDF",
        "size_mb": 2.9,
        "upload_date": "2026-02-22",
        "description": "Case studies on ethics, whistleblowing, and legal compliance in corporate management."
    },
    {
        "id": 511,
        "title": "Signals and Systems: Fourier and Laplace Transform Notes",
        "category": "Engineering",
        "author": "Dr. Manoj Joshi",
        "file_path": "docs/engg/signals_systems.pdf",
        "format": "PDF",
        "size_mb": 7.3,
        "upload_date": "2026-02-28",
        "description": "Frequency domain transformations and pole-zero stability analyses in linear systems."
    }
]

# ==============================================================================
# 3. LIBRARY MEMBERS (At least 10 members: Students, Faculty, Research Scholars)
# ==============================================================================
members = [
    {
        "id": 1001,
        "name": "Aarav Sharma",
        "email": "aarav.sharma@univ.edu",
        "contact": "+91-9876543210",
        "membership_type": "Student"
    },
    {
        "id": 1002,
        "name": "Ananya Patel",
        "email": "ananya.patel@univ.edu",
        "contact": "+91-9876543211",
        "membership_type": "Student"
    },
    {
        "id": 1003,
        "name": "Dr. Rajesh Kothari",
        "email": "rajesh.kothari@univ.edu",
        "contact": "+91-9876543212",
        "membership_type": "Faculty"
    },
    {
        "id": 1004,
        "name": "Sneha Iyer",
        "email": "sneha.iyer@univ.edu",
        "contact": "+91-9876543213",
        "membership_type": "Research Scholar"
    },
    {
        "id": 1005,
        "name": "Vikram Singh",
        "email": "vikram.singh@univ.edu",
        "contact": "+91-9876543214",
        "membership_type": "Student"
    },
    {
        "id": 1006,
        "name": "Dr. Meenakshi Sundaram",
        "email": "meenakshi.s@univ.edu",
        "contact": "+91-9876543215",
        "membership_type": "Faculty"
    },
    {
        "id": 1007,
        "name": "Rohan Deshmukh",
        "email": "rohan.deshmukh@univ.edu",
        "contact": "+91-9876543216",
        "membership_type": "Student"
    },
    {
        "id": 1008,
        "name": "Kavita Verma",
        "email": "kavita.verma@univ.edu",
        "contact": "+91-9876543217",
        "membership_type": "Research Scholar"
    },
    {
        "id": 1009,
        "name": "Aditya Joshi",
        "email": "aditya.joshi@univ.edu",
        "contact": "+91-9876543218",
        "membership_type": "Student"
    },
    {
        "id": 1010,
        "name": "Pooja Hegde",
        "email": "pooja.hegde@univ.edu",
        "contact": "+91-9876543219",
        "membership_type": "Student"
    },
    {
        "id": 1011,
        "name": "Prof. Harish Nair",
        "email": "harish.nair@univ.edu",
        "contact": "+91-9876543220",
        "membership_type": "Faculty"
    }
]

# ==============================================================================
# 4. INITIAL ISSUED BOOK RECORDS
# ==============================================================================
issued_records = [
    {
        "issue_id": 201,
        "book_id": 102,
        "book_title": "Clean Code: A Handbook of Agile Software Craftsmanship",
        "member_id": 1001,
        "member_name": "Aarav Sharma",
        "issue_date": "2026-02-15",
        "due_date": "2026-03-01",
        "status": "Active"
    },
    {
        "issue_id": 202,
        "book_id": 104,
        "book_title": "Artificial Intelligence: A Modern Approach",
        "member_id": 1004,
        "member_name": "Sneha Iyer",
        "issue_date": "2026-02-18",
        "due_date": "2026-03-04",
        "status": "Active"
    },
    {
        "issue_id": 203,
        "book_id": 111,
        "book_title": "Marketing Management",
        "member_id": 1005,
        "member_name": "Vikram Singh",
        "issue_date": "2026-02-20",
        "due_date": "2026-03-06",
        "status": "Active"
    }
]

# ==============================================================================
# 5. INITIAL RESERVATION QUEUE (Waiting list for issued/unavailable books)
# ==============================================================================
sample_reservations = [
    {
        "reservation_id": 301,
        "book_id": 102,
        "book_title": "Clean Code: A Handbook of Agile Software Craftsmanship",
        "member_id": 1002,
        "member_name": "Ananya Patel",
        "request_date": "2026-02-19"
    },
    {
        "reservation_id": 302,
        "book_id": 102,
        "book_title": "Clean Code: A Handbook of Agile Software Craftsmanship",
        "member_id": 1007,
        "member_name": "Rohan Deshmukh",
        "request_date": "2026-02-21"
    },
    {
        "reservation_id": 303,
        "book_id": 104,
        "book_title": "Artificial Intelligence: A Modern Approach",
        "member_id": 1009,
        "member_name": "Aditya Joshi",
        "request_date": "2026-02-22"
    }
]

# ==============================================================================
# 6. LIBRARY CATEGORIES & CONNECTED GRAPH SECTIONS
# ==============================================================================
library_categories = [
    "Computer Science",
    "Data Science",
    "Mathematics",
    "Business",
    "Literature",
    "Engineering"
]

category_connections = [
    ("Computer Science", "Data Science"),
    ("Computer Science", "Mathematics"),
    ("Computer Science", "Engineering"),
    ("Data Science", "Mathematics"),
    ("Data Science", "Business"),
    ("Mathematics", "Engineering"),
    ("Business", "Literature")
]
