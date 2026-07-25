async function uploadResume() {

    let fileInput = document.getElementById("resumeFile");
    let file = fileInput.files[0];


    if (!file) {

        alert("Please select a resume");
        return;

    }


    let formData = new FormData();

    formData.append("file", file);


    document.getElementById("result").innerHTML =
    "<h3>⏳ Analyzing Resume...</h3>";



    let response = await fetch(
        "/upload-resume",
        {
            method: "POST",
            body: formData
        }
    );


    let data = await response.json();



    if(data.success) {


        document.getElementById("result").innerHTML = `

        <div class="analysis-card">

            <h2>Candidate Analysis</h2>

            <p><b>File:</b> ${data.filename}</p>


            <h3>AI Report</h3>

            <pre>
${data.ai_analysis}
            </pre>


        </div>

        `;


    }

    else {

        document.getElementById("result").innerHTML =
        `
        <h3>Error</h3>
        <p>${data.error}</p>
        `;

    }

}
async function loadDashboard(){

    let response = await fetch("/dashboard");

    let data = await response.json();


    document.getElementById("dashboardResult").innerHTML = `

        <h3>Total Resumes:
        ${data.dashboard.total_resumes}
        </h3>

    `;

}
async function loadDashboard(){

    let response = await fetch("/dashboard");

    let data = await response.json();


    document.getElementById("dashboardResult").innerHTML = `

        <h3>
        Total Resumes: ${data.dashboard.total_resumes}
        </h3>

    `;

}