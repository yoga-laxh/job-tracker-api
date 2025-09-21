# job-tracker-api

This is a backend service for tracking job applications, recruiter contacts, and application status. It is built with FastAPI, PostgreSQL, and Docker, and can be deployed to cloud environments such as AWS EC2.

Features
User registration and login with JWT-based authentication
Add, update, delete, and filter job applications
Store recruiter contact information
Track application progress through different statuses Containerized with Docker for easy deployment Architecture

The system follows a straightforward design:

User (Frontend / Postman / CLI)
        |
        v
FastAPI Backend (Authentication + CRUD + Analytics)
        |
        v
PostgreSQL Database (Users, Applications, Recruiters)
        |
        v
JSON Response


Tech Stack
Backend: FastAPI (Python)
Database: PostgreSQL with SQLAlchemy ORM
Authentication: JWT with Passlib (bcrypt)
Deployment: Docker, AWS EC2
Validation: Pydantic

Setup Instructions
1. Clone Repository
git clone https://github.com/your-username/job-tracker-api.git
cd job-tracker-api

2. Create Virtual Environment
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows

3. Install Dependencies
pip install -r requirements.txt

4. Configure Database
Update the connection string in db.py:
DATABASE_URL = "postgresql://username:password@localhost/jobtracker"

5. Run Application
uvicorn app.main:app --reload

API docs will be available at: http://127.0.0.1:8000/docs
API Endpoints
Authentication
POST /auth/register → Register a new user
POST /auth/login → Login and receive JWT token

Job Applications
POST /applications/ → Add a new job application
GET /applications/ → Retrieve all applications
PUT /applications/{id} → Update an application
DELETE /applications/{id} → Delete an application

Deployment with Docker

Build the image:
docker build -t job-tracker-api .

Run the container:
docker run -d -p 8000:8000 job-tracker-api

Future Work
 => Recruiter contact management endpoints
 => Analytics endpoints for application statistics
 => CI/CD pipelines for automated deployment
 => AI-based job recommendation or resume matching

Author
Yogalakshmi Venkatesan
LinkedIn | GitHub
