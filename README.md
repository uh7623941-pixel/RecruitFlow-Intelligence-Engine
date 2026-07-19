# RecruitFlow Intelligence Engine

An AI-powered Resume Intelligence Engine built with FastAPI and Google Gemini.

## Features

- Upload PDF & DOCX resumes
- Resume text extraction
- AI-powered resume analysis
- SQLite database storage
- Search resumes
- Delete resumes
- Generate PDF reports
- Dashboard statistics

## Tech Stack

- Python
- FastAPI
- SQLite
- Google Gemini API
- ReportLab
- PyPDF2
- Python-docx

## Run

```bash
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Open:

http://127.0.0.1:8000/docs