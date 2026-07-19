from fastapi import FastAPI
from app.routes.upload_routes import router
from app.database.database import create_database

print(">>> MAIN.PY LOADED <<<")

app = FastAPI(
    title="RecruitFlow Intelligence Engine",
    version="1.0"
)
create_database()
# Include all API routes
app.include_router(router)

@app.get("/")
def home():
    return {
        "message": "RecruitFlow Intelligence Engine Running Successfully"
    }