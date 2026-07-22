from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.routes.upload_routes import router
from app.database.database import create_database


print(">>> MAIN.PY LOADED <<<")


app = FastAPI(
    title="RecruitFlow Intelligence Engine",
    version="1.0"
)


# Connect Frontend Folder

app.mount(
    "/frontend",
    StaticFiles(directory="frontend"),
    name="frontend"
)


# Home Page

@app.get("/")
def home():

    return FileResponse(
        "frontend/index.html"
    )


# Create Database

create_database()


# Include API Routes

app.include_router(router)