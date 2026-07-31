// ======================================================
// Authentication
// ======================================================

if (!getToken()) {

    window.location.replace("index.html");

}

document.getElementById("logoutBtn").onclick = logout;


// ======================================================
// Show Selected File
// ======================================================

document
.getElementById("resumeFile")
.addEventListener(

"change",

function(){

    const selectedFile =
        document.getElementById("selectedFile");

    if(this.files.length){

        selectedFile.innerHTML =
            "✅ " + this.files[0].name;

    }

    else{

        selectedFile.innerHTML =
            "No file selected";

    }

});


// ======================================================
// Load Jobs
// ======================================================

async function loadJobs(){

    try{

        const response = await fetch(

            `${API_BASE_URL}/jobs`,

            {

                headers:{

                    Authorization:
                    `Bearer ${getToken()}`

                }

            }

        );

        if(response.status===401){

            logout();

            return;

        }

        if(!response.ok){

            throw new Error("Unable to load jobs.");

        }

        const jobs =
            await response.json();

        const select =
            document.getElementById("jobSelect");

        select.innerHTML = "";

        if(jobs.length===0){

            select.innerHTML =

            `<option value="">No Jobs Found</option>`;

            return;

        }

        jobs.forEach(job=>{

            select.innerHTML += `

<option value="${job.id}">

${job.title}

</option>

`;

        });

    }

    catch(error){

        console.error(error);

        alert("Unable to load jobs.");

    }

}


// ======================================================
// Upload Resume
// ======================================================

document

.getElementById("uploadForm")

.addEventListener(

"submit",

async function(e){

    e.preventDefault();

    const jobId =
        document.getElementById("jobSelect").value;

    const file =
        document.getElementById("resumeFile").files[0];

    if(!file){

        alert("Please select a PDF file.");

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

    const button =
        document.querySelector(".upload-btn");

    button.disabled = true;

    button.innerHTML =
        "Uploading...";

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

                alert(data.detail || "Upload failed.");

                button.disabled = false;

                button.innerHTML = "🚀 Analyze Resume";

                return;

            }

            showATSResult(data);

            button.disabled = false;

            button.innerHTML = "🚀 Analyze Resume";

            document.getElementById(

                "resultCard"

            ).scrollIntoView({

                behavior:"smooth"

            });

        }

        catch(error){

            console.log(error);

            alert("Upload failed.");

            button.disabled = false;

            button.innerHTML = "🚀 Analyze Resume";

        }

    }

);


// ======================================================
// ATS Result
// ======================================================

function showATSResult(data){

    const ats = data.ats_result;

    let scoreClass = "score-red";

    let badgeClass = "badge-red";

    let progressClass = "progress-red";

    if(ats.ats_score >= 80){

        scoreClass = "score-green";

        badgeClass = "badge-green";

        progressClass = "progress-green";

    }

    else if(ats.ats_score >= 60){

        scoreClass = "score-orange";

        badgeClass = "badge-orange";

        progressClass = "progress-orange";

    }

    document.getElementById(

        "resultCard"

    ).style.display = "block";

    document.getElementById(

        "atsResult"

    ).innerHTML = `

<div class="ats-card">

<div class="score-circle ${scoreClass}">

${ats.ats_score.toFixed(1)}%

</div>

<div class="score-label">

ATS SCORE

</div>

<div class="progress">

<div

class="progress-bar ${progressClass}"

style="width:${ats.ats_score}%">

</div>

</div>

<div class="stat-grid">

<div class="stat-card">

<div class="stat-title">

Similarity

</div>

<div class="stat-value">

${ats.similarity.toFixed(1)}%

</div>

</div>

<div class="stat-card">

<div class="stat-title">

Recommendation

</div>

<div class="badge ${badgeClass}">

${ats.recommendation}

</div>

</div>

</div>

<hr>

<h3>

✅ Matched Skills

</h3>

<div class="skill-list">

${ats.matched_skills.map(

skill=>`

<span class="skill-chip">

${skill}

</span>

`

).join("")}

</div>

<hr>

<h3>

❌ Missing Skills

</h3>

<div class="skill-list">

${ats.missing_skills.map(

skill=>`

<span class="skill-chip missing-chip">

${skill}

</span>

`

).join("")}

</div>

</div>

`;

}


// ======================================================
// Start
// ======================================================

loadJobs();    