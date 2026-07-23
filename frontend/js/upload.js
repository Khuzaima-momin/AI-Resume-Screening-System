// =========================
// Authentication
// =========================

if (!getToken()) {

    window.location.replace("index.html");

}

document.getElementById(
    "logoutBtn"
).onclick = logout;


// =========================
// Load Recruiter's Jobs
// =========================

async function loadJobs() {

    try {

        const response = await fetch(

            `${API_BASE_URL}/jobs`,

            {

                headers: {

                    Authorization:
                        `Bearer ${getToken()}`

                }

            }

        );

        if (response.status === 401) {

            logout();

            return;

        }

        const jobs = await response.json();

        const select = document.getElementById(
            "jobSelect"
        );

        select.innerHTML = "";

        if (jobs.length === 0) {

            select.innerHTML =
                `<option value="">No Jobs Found</option>`;

            return;

        }

        jobs.forEach(job => {

            select.innerHTML += `

            <option value="${job.id}">

                ${job.title}

            </option>

            `;

        });

    }

    catch (error) {

        console.log(error);

        alert("Unable to load jobs.");

    }

}


// =========================
// Upload Resume
// =========================

document.getElementById(

    "uploadForm"

).addEventListener(

    "submit",

    async function(e){

        e.preventDefault();

        const jobId = document.getElementById(
            "jobSelect"
        ).value;

        const file = document.getElementById(
            "resumeFile"
        ).files[0];

        if(!file){

            alert("Please choose a PDF.");

            return;

        }

        const formData = new FormData();

        formData.append(
            "job_id",
            jobId
        );

        formData.append(
            "file",
            file
        );

        const button = document.querySelector(".btn");

        button.disabled = true;

        button.innerText = "Uploading...";

        try{

            const response = await fetch(

                `${API_BASE_URL}/resume/upload`,

                {

                    method:"POST",

                    headers:{

                        Authorization:
                        `Bearer ${getToken()}`

                    },

                    body:formData

                }

            );

            if(response.status===401){

                logout();

                return;

            }

            const data = await response.json();

            if(!response.ok){

                alert(data.detail);

                button.disabled=false;

                button.innerText="Upload Resume";

                return;

            }

            showATSResult(data);

            button.disabled=false;

            button.innerText="Upload Resume";

        }

        catch(error){

            console.log(error);

            alert("Upload failed.");

            button.disabled=false;

            button.innerText="Upload Resume";

        }

    }

);


// =========================
// Display ATS Result
// =========================

function showATSResult(data){

    const ats=data.ats_result;

    let color="red";

    if(ats.ats_score>=80){

        color="green";

    }

    else if(ats.ats_score>=60){

        color="orange";

    }

    document.getElementById("resultCard").style.display="block";

    document.getElementById("atsResult").innerHTML=

`

<div class="ats-card">

<div class="score-circle ${color}">

${ats.ats_score}%

</div>

<h2 style="text-align:center;margin-top:20px;">

ATS SCORE

</h2>

<p style="text-align:center;">

Similarity

<b>

${ats.similarity.toFixed(1)}%

</b>

</p>

<div class="section-title">

Matched Skills

</div>

${ats.matched_skills.map(

skill=>`<span class="skill-chip">${skill}</span>`

).join("")}

<div class="section-title">

Missing Skills

</div>

${ats.missing_skills.map(

skill=>`<span class="skill-chip missing-chip">${skill}</span>`

).join("")}

<div class="section-title">

Recommendation

</div>

<p>

${ats.recommendation}

</p>

</div>

`;

}

// =========================
// Initialize Page
// =========================

loadJobs();

