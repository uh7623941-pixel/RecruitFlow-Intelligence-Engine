# 🚀 RecruitFlow Intelligence Engine

## AI Powered Resume Analysis System

RecruitFlow Intelligence Engine is an AI-based resume analysis platform that automatically uploads, parses, and analyzes resumes using Gemini AI.

The system helps recruiters quickly understand candidate profiles, skills, education, experience, and suitable job roles.

---

# ✨ Features

✅ Resume Upload (PDF/DOCX)

✅ AI Resume Analysis using Gemini AI

✅ Automatic Resume Parsing

✅ Candidate Summary Generation

✅ Skills Extraction

✅ Education Analysis

✅ Experience Analysis

✅ Suggested Job Roles

✅ Resume Database Management

✅ View All Resumes

✅ Search Resume

✅ Delete Resume

✅ Download AI Report PDF

✅ Dashboard Analytics

---

# 🛠 Tech Stack

## Backend

- Python
- FastAPI
- SQLite

## AI

- Google Gemini API

## Frontend

- HTML
- CSS
- JavaScript

## Libraries

- PyPDF2
- python-docx
- google-genai
- python-multipart

---

# 📂 Project Structure

```
RecruitFlow-Intelligence-Engine

│
├── app
│   │
│   ├── parser
│   │   └── resume_parser.py
│   │
│   ├── ai_engine
│   │   └── gemini_service.py
│   │
│   ├── database
│   │   └── database.py
│   │
│   ├── routes
│   │   └── upload_routes.py
│   │
│   └── utils
│       └── pdf_generator.py
│
├── frontend
│   │
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── uploads
│
├── main.py
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```

---

# ▶️ How To Run Project

## 1. Clone Repository

```
git clone https://github.com/uh7623941-pixel/RecruitFlow-Intelligence-Engine.git
```

---

## 2. Create Virtual Environment

```
python -m venv venv
```

Activate environment:

Windows:

```
venv\Scripts\activate
```

---

## 3. Install Dependencies

```
pip install -r requirements.txt
```

---

## 4. Add Gemini API Key

Create `.env` file:

```
GOOGLE_API_KEY=your_api_key_here
```

---

## 5. Run Application

```
python -m uvicorn main:app --reload
```

---

## 🌐 Application URL

```
http://127.0.0.1:8000
```

---

## 📘 API Documentation

FastAPI Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

---

# 🤖 AI Workflow

1. User uploads resume

2. Resume text is extracted

3. Gemini AI analyzes candidate information

4. Skills, education, experience and job roles are generated

5. Data is stored in SQLite database

6. Recruiter can view, search and download reports

---

# 🎯 Future Improvements

- User Authentication

- Advanced Candidate Ranking

- Multiple Resume Comparison

- Recruiter Dashboard

- Cloud Deployment

- AI Based Candidate Matching

---

# 👩‍💻 Developer

**Umme Hani**

BCA Student | AI & Software Development Enthusiast
# 📸 Screenshots

## Home Page

![Home](screenshots/home.png)


## Dashboard

![Dashboard](screenshots/dashboard.png)


## AI Resume Analysis

![Analysis](screenshots/analysis.png)