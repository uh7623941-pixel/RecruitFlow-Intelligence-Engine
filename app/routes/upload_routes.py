from fastapi import APIRouter, UploadFile, File
from app.parser.resume_parser import ResumeParser
from app.ai_engine.gemini_service import GeminiService
from app.utils.pdf_generator import generate_pdf
from app.database.database import (
    save_resume,
    get_all_resumes,
    get_resume_by_id,
    delete_resume,
    search_resume,
    get_dashboard_stats
)
import os
import shutil

router = APIRouter()

print(">>> upload_routes.py imported <<<")

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    print("===== REQUEST RECEIVED =====")

    try:
        print("1. Endpoint reached")

        # Allowed file types
        allowed_extensions = [".pdf", ".docx"]
        extension = os.path.splitext(file.filename)[1].lower()

        print("2. Extension:", extension)

        if extension not in allowed_extensions:
            print("3. Invalid file type")
            return {
                "success": False,
                "message": "Only PDF and DOCX files are allowed."
            }

        # Save uploaded file
        file_path = os.path.join(UPLOAD_FOLDER, file.filename)

        print("4. Saving file:", file_path)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        print("5. File saved successfully")

        # Parse Resume
        parser = ResumeParser()

        print("6. ResumeParser created")

        resume_text = parser.extract_text(file_path)

        print("7. Resume parsed")

        # Gemini AI
        gemini = GeminiService()

        print("8. GeminiService created")

        prompt = f"""
Analyze the following resume.

Provide the following information:

1. Candidate Summary
2. Skills
3. Education
4. Experience
5. Suggested Job Role

Resume:

{resume_text}
"""

        print("9. Sending prompt to Gemini")

        ai_response = gemini.generate_response(prompt)

        print("10. Gemini response received")

        # Save into SQLite Database
        save_resume(
            file.filename,
            extension,
            resume_text,
            ai_response
        )

        print("11. Resume Saved In Database")

        # Final Response
        return {
            "success": True,
            "filename": file.filename,
            "file_type": extension,
            "resume_text": resume_text,
            "ai_analysis": ai_response,
            "message": "Resume uploaded, analyzed and saved successfully."
        }

    except Exception as e:
        print("ERROR:", e)

        import traceback
        traceback.print_exc()

        return {
            "success": False,
            "error": str(e)
        }
@router.get("/resumes")
def view_all_resumes():

    data = get_all_resumes()

    resumes = []

    for row in data:

        resumes.append({
            "id": row[0],
            "filename": row[1],
            "file_type": row[2],
            "resume_text": row[3],
            "ai_analysis": row[4]
        })

    return {
        "success": True,
        "total_resumes": len(resumes),
        "data": resumes
    }
@router.get("/resume/{resume_id}")
def view_resume(resume_id: int):

    data = get_resume_by_id(resume_id)

    if data is None:
        return {
            "success": False,
            "message": "Resume not found."
        }

    return {
        "success": True,
        "data": {
            "id": data[0],
            "filename": data[1],
            "file_type": data[2],
            "resume_text": data[3],
            "ai_analysis": data[4]
        }
    }
@router.delete("/resume/{resume_id}")
def remove_resume(resume_id: int):

    data = get_resume_by_id(resume_id)

    if data is None:
        return {
            "success": False,
            "message": "Resume not found."
        }

    delete_resume(resume_id)

    return {
        "success": True,
        "message": f"Resume ID {resume_id} deleted successfully."
    }
@router.get("/search-resume/{filename}")
def search(filename: str):

    data = search_resume(filename)

    resumes = []

    for row in data:

        resumes.append({
            "id": row[0],
            "filename": row[1],
            "file_type": row[2],
            "resume_text": row[3],
            "ai_analysis": row[4]
        })

    return {
        "success": True,
        "total_found": len(resumes),
        "results": resumes
    }
from fastapi.responses import FileResponse


@router.get("/download-pdf/{resume_id}")
def download_pdf(resume_id: int):

    data = get_resume_by_id(resume_id)

    if data is None:
        return {
            "success": False,
            "message": "Resume not found."
        }

    pdf_file = generate_pdf(
        data[1],
        data[4]
    )

    return FileResponse(
        path=pdf_file,
        filename=pdf_file,
        media_type="application/pdf"
    )
@router.get("/dashboard")
def dashboard():

    stats = get_dashboard_stats()

    return {
        "success": True,
        "dashboard": stats
    }