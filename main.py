from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse

from app.routes import upload_routes


print(">>> MAIN.PY LOADED <<<")


app = FastAPI(
    title="RecruitFlow Intelligence Engine",
    description="AI Powered Resume Analysis System",
    version="1.0"
)


# API routes
app.include_router(
    upload_routes.router
)


# Frontend folder
app.mount(
    "/frontend",
    StaticFiles(directory="frontend"),
    name="frontend"
)



@app.get("/", response_class=HTMLResponse)
def home():

    return """

<!DOCTYPE html>

<html>

<head>

<title>
RecruitFlow Intelligence Engine
</title>


<link rel="stylesheet" href="/frontend/style.css">


</head>


<body>
<nav class="navbar">

    <h2>
    RecruitFlow AI
    </h2>

    <span>
    Resume Intelligence Platform
    </span>

</nav>


<div class="container">


<h1>
RecruitFlow Intelligence Engine
</h1>


<p>
AI Powered Resume Analysis System
</p>



<div class="upload-box">


<h2>
Upload Resume
</h2>


<input 
type="file"
id="resumeFile"
accept=".pdf,.docx"
>


<button onclick="uploadResume()">
Analyze Resume
</button>


</div>



<div id="result"></div>




<div class="dashboard-box">


<h2>
Dashboard
</h2>


<button onclick="loadDashboard()">

View Dashboard

</button>



<div id="dashboardResult" class="dashboard-cards">

</div>



</div>

<div class="resume-list-box">

<h2>
All Resumes
</h2>


<button onclick="loadResumes()">
View All Resumes
</button>


<div id="resumeList">

</div>


</div>
<div class="search-box">

<h2>
Search Resume
</h2>


<input 
type="text"
id="searchName"
placeholder="Enter filename"
>


<button onclick="searchResume()">
Search
</button>


<div id="searchResult">

</div>


</div>

</div>




<script src="/frontend/script.js"></script>


</body>

</html>

"""