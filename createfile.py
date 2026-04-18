import os

# Ensure folder exists
os.makedirs("resumes", exist_ok=True)

resumes = [
    {
        "filename": "resume_john.txt",
        "content": """John Doe
Email: john.doe@email.com
Phone: 9876543210

Skills:
Python, Machine Learning, SQL, Pandas

Experience:
3 years as Data Analyst at ABC Corp

Education:
B.Tech in Computer Science

Projects:
- House Price Prediction
- Customer Segmentation
"""
    },
    {
        "filename": "resume_anna.txt",
        "content": """Anna Smith
Email: anna.smith@email.com
Phone: 9123456780

Skills:
Java, Spring Boot, Microservices, Docker

Experience:
5 years as Backend Developer at XYZ Ltd

Education:
M.Tech in Software Engineering

Projects:
- E-commerce Backend System
- Payment Gateway Integration
"""
    },
    {
        "filename": "resume_mike.txt",
        "content": """Mike Johnson
Email: mike.j@email.com
Phone: 9988776655

Skills:
Python, Deep Learning, OpenCV, YOLO

Experience:
2 years as AI Engineer

Education:
B.Sc in Data Science

Projects:
- Face Detection System
- Object Detection with YOLO
"""
    },
    {
        "filename": "resume_sara.txt",
        "content": """Sara Williams
Email: sara.w@email.com
Phone: 9090909090

Skills:
SQL, Excel, Power BI, Data Visualization

Experience:
4 years as Business Analyst

Education:
MBA in Business Analytics

Projects:
- Sales Dashboard
- Customer Insights Analysis
"""
    },
    {
        "filename": "resume_raj.txt",
        "content": """Raj Kumar
Email: raj.k@email.com
Phone: 9012345678

Skills:
Python, FastAPI, Django, REST APIs

Experience:
3 years as Backend Developer

Education:
B.Tech in Information Technology

Projects:
- REST API for Inventory System
- Blog Platform Backend
"""
    }
]

# Create files
for resume in resumes:
    filepath = os.path.join("resumes", resume["filename"])
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(resume["content"])

print("5 dummy resume files created in 'resumes/' folder.")