// =========================
// Authentication Check
// =========================

if (!getToken()) {

    window.location.replace("index.html");

}

// =========================
// Logout
// =========================

document.getElementById(
    "logoutBtn"
).onclick = function () {

    logout();

};

// =========================
// Load Jobs
// =========================

async function loadJobs() {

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

    const tbody = document.querySelector(
        "#jobsTable tbody"
    );

    tbody.innerHTML = "";

    jobs.forEach(job => {

        tbody.innerHTML += `

        <tr>

            <td>${job.id}</td>

            <td>${job.title}</td>

            <td>${job.company}</td>

            <td>${job.experience}</td>

            <td>${job.education}</td>

            <td>

                <button
                    class="delete-btn"
                    onclick="deleteJob(${job.id})">

                    Delete

                </button>

            </td>

        </tr>

        `;

    });

}

// =========================
// Create Job
// =========================

document.getElementById(

    "jobForm"

).addEventListener(

    "submit",

    async function (e) {

        e.preventDefault();

        const body = {

            title:

                document.getElementById(
                    "title"
                ).value,

            company:

                document.getElementById(
                    "company"
                ).value,

            experience:

                document.getElementById(
                    "experience"
                ).value,

            education:

                document.getElementById(
                    "education"
                ).value,

            description:

                document.getElementById(
                    "description"
                ).value,

            required_skills:

                document.getElementById(
                    "skills"
                ).value

                .split(",")

                .map(

                    skill => skill.trim()

                )

        };

        const response = await fetch(

            `${API_BASE_URL}/jobs`,

            {

                method: "POST",

                headers: {

                    "Content-Type":

                        "application/json",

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

            const error = await response.json();

            alert(

                error.detail ||

                "Unable to create job."

            );

            return;

        }

        alert(

            "Job created successfully."

        );

        document.getElementById(

            "jobForm"

        ).reset();

        loadJobs();

    }

);

// =========================
// Delete Job
// =========================

async function deleteJob(id) {

    if (

        !confirm(

            "Delete this job?"

        )

    ) {

        return;

    }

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

    loadJobs();

}

// =========================
// Start
// =========================

loadJobs();