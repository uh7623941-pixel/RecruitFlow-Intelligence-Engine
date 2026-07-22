async function uploadResume() {

    const fileInput = document.getElementById("resumeFile");

    const resultBox = document.getElementById("result");


    if (fileInput.files.length === 0) {

        resultBox.innerHTML = "Please select a resume file.";

        return;

    }


    const file = fileInput.files[0];


    const formData = new FormData();

    formData.append("file", file);



    resultBox.innerHTML = "Analyzing resume... Please wait.";



    try {


        const response = await fetch(
            "http://127.0.0.1:8000/upload-resume",
            {

                method: "POST",

                body: formData

            }
        );



        const data = await response.json();



        resultBox.innerHTML = JSON.stringify(
            data,
            null,
            2
        );


    }


    catch(error) {


        resultBox.innerHTML =
        "Error connecting to server.";


        console.log(error);

    }

}