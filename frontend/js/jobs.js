// ======================================================
// Authentication
// ======================================================

if (!getToken()) {

    window.location.replace("index.html");

}

document.getElementById("logoutBtn").onclick = logout;


// ======================================================
// Global Variables
// ======================================================

let allJobs = [];


// ======================================================
// Load Jobs
// ======================================================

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

        if (!response.ok) {

            throw new Error("Unable to load jobs.");

        }

        allJobs = await response.json();

        updateStatistics(allJobs);

        populateJobTable(allJobs);

    }

    catch (error) {

        console.error(error);

        alert("Unable to load jobs.");

    }

}


// ======================================================
// Statistics
// ======================================================

function updateStatistics(jobs) {

    document.getElementById("totalJobs").innerText =
        jobs.length;

    const companies = new Set();

    let totalSkills = 0;

    jobs.forEach(job => {

        if (job.company) {

            companies.add(job.company);

        }

        if (job.required_skills) {

            if (Array.isArray(job.required_skills)) {

                totalSkills += job.required_skills.length;

            }

            else if (typeof job.required_skills === "string") {

                totalSkills +=
                    job.required_skills
                    .split(",")
                    .filter(s => s.trim() !== "")
                    .length;

            }

        }

    });

    document.getElementById("totalCompanies").innerText =
        companies.size;

    document.getElementById("totalSkills").innerText =
        totalSkills;

    document.getElementById("activeJobs").innerText =
        jobs.length;

}


// ======================================================
// Render Jobs Table
// ======================================================

function populateJobTable(jobs) {

    const tbody =
        document.querySelector("#jobsTable tbody");

    tbody.innerHTML = "";

    if (jobs.length === 0) {

        tbody.innerHTML = `

<tr>

<td colspan="6" style="text-align:center;padding:30px;">

No Jobs Found

</td>

</tr>

`;

        return;

    }

    jobs.forEach(job => {

        tbody.innerHTML += `

<tr>

<td>

${job.id}

</td>

<td>

<strong>${job.title}</strong>

</td>

<td>

${job.company}

</td>

<td>

${job.experience}

</td>

<td>

${job.education || "-"}

</td>

<td>

<button
class="btn"
onclick="deleteJob(${job.id})">

🗑 Delete

</button>

</td>

</tr>

`;

    });

}


// ======================================================
// Search Jobs
// ======================================================

const searchBox =
    document.getElementById("jobSearch");

if (searchBox) {

    searchBox.addEventListener(

        "keyup",

        function () {

            const keyword =
                this.value.toLowerCase();

            const filtered =
                allJobs.filter(job => {

                    return (

                        (job.title || "")
                        .toLowerCase()
                        .includes(keyword)

                        ||

                        (job.company || "")
                        .toLowerCase()
                        .includes(keyword)

                        ||

                        (job.education || "")
                        .toLowerCase()
                        .includes(keyword)

                        ||

                        (job.experience || "")
                        .toLowerCase()
                        .includes(keyword)

                    );

                });

            updateStatistics(filtered);

            populateJobTable(filtered);

        }

    );

}

// ======================================================
// Create Job
// ======================================================

document.getElementById(

    "jobForm"

).addEventListener(

    "submit",

    async function (e) {

        e.preventDefault();

        const button =
            this.querySelector("button");

        button.disabled = true;
        button.innerHTML = "Creating...";

        const body = {

            title:
                document.getElementById("title").value.trim(),

            company:
                document.getElementById("company").value.trim(),

            experience:
                document.getElementById("experience").value.trim(),

            education:
                document.getElementById("education").value.trim(),

            description:
                document.getElementById("description").value.trim(),

            required_skills:

                document
                .getElementById("skills")
                .value
                .split(",")

                .map(skill => skill.trim())

                .filter(skill => skill !== "")

        };

        try {

            const response = await fetch(

                `${API_BASE_URL}/jobs`,

                {

                    method: "POST",

                    headers: {

                        "Content-Type": "application/json",

                        Authorization:
                            `Bearer ${getToken()}`

                    },

                    body: JSON.stringify(body)

                }

            );

            if (response.status === 401) {

                logout();

                return;

            }

            if (!response.ok) {

                const error =
                    await response.json();

                throw new Error(

                    error.detail ||

                    "Unable to create job."

                );

            }

            alert("✅ Job created successfully.");

            document
                .getElementById("jobForm")
                .reset();

            await loadJobs();

        }

        catch (error) {

            console.error(error);

            alert(error.message);

        }

        finally {

            button.disabled = false;

            button.innerHTML = "🚀 Create Job";

        }

    }

);


// ======================================================
// Delete Job
// ======================================================

async function deleteJob(id) {

    const confirmDelete = confirm(

        "Are you sure you want to delete this job?\n\nThis action cannot be undone."

    );

    if (!confirmDelete) {

        return;

    }

    try {

        const response = await fetch(

            `${API_BASE_URL}/jobs/${id}`,

            {

                method: "DELETE",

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

        if (!response.ok) {

            throw new Error(

                "Unable to delete job."

            );

        }

        alert("🗑 Job deleted successfully.");

        await loadJobs();

    }

    catch (error) {

        console.error(error);

        alert(error.message);

    }

}


// ======================================================
// Future Functions
// ======================================================

// Edit Job
// Duplicate Job
// Archive Job
// View Candidates
//
// These features will be added in future milestones.


// ======================================================
// Initialize
// ======================================================

document.addEventListener(

    "DOMContentLoaded",

    function () {

        loadJobs();

    }

);