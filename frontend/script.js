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
        "Analyzing Resume...";


    let response = await fetch(
        "/upload-resume",
        {
            method: "POST",
            body: formData
        }
    );


    let data = await response.json();


    document.getElementById("result").innerHTML = `

        <h2>Candidate Analysis</h2>

        <pre>
${data.ai_analysis}
        </pre>

    `;

}