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



    if (data.success) {


        document.getElementById("result").innerHTML = `

        <div class="analysis-card">

            <h2>Candidate Analysis</h2>


            <p>
            <b>File:</b> ${data.filename}
            </p>


            <h3>AI Report</h3>


            <pre>
${data.ai_analysis}
            </pre>


        </div>

        `;


    }

    else {


        document.getElementById("result").innerHTML = `

        <h3>Error</h3>

        <p>
        ${data.error}
        </p>

        `;


    }

}





async function loadDashboard(){


    let response = await fetch("/dashboard");


    let data = await response.json();



    document.getElementById("dashboardResult").innerHTML = `



    <div class="card">


        <h3>
        Total Resumes
        </h3>


        <h1>
        ${data.dashboard.total_resumes}
        </h1>


    </div>




    <div class="card">


        <h3>
        System Status
        </h3>


        <h1>
        Active
        </h1>


    </div>



    `;


}







async function loadResumes(){


    let response = await fetch("/resumes");


    let data = await response.json();



    let html = "";



    data.data.forEach(resume => {



        html += `


        <div class="resume-card">


            <h3>
            ${resume.filename}
            </h3>


            <p>
            File Type: ${resume.file_type}
            </p>



            <button onclick="downloadPDF(${resume.id})">

            Download PDF

            </button>


        </div>


        `;


    });



    document.getElementById("resumeList").innerHTML = html;


}







function downloadPDF(id){


    window.open(

        `/download-pdf/${id}`,

        "_blank"

    );


}async function searchResume(){


    let name = document.getElementById("searchName").value;


    if(!name){

        alert("Enter filename");

        return;

    }


    let response = await fetch(
        `/search-resume/${name}`
    );


    let data = await response.json();



    let html = "";



    data.results.forEach(resume => {


        html += `


        <div class="resume-card">


        <h3>
        ${resume.filename}
        </h3>


        <button onclick="deleteResume(${resume.id})">
        Delete
        </button>


        </div>


        `;


    });



    document.getElementById("searchResult").innerHTML = html;


}







async function deleteResume(id){


    let confirmDelete = confirm(
        "Are you sure you want to delete?"
    );


    if(!confirmDelete){

        return;

    }



    let response = await fetch(
        `/resume/${id}`,
        {
            method:"DELETE"
        }
    );


    let data = await response.json();


    alert(data.message);


    loadResumes();


}