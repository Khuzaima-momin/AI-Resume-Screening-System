// =========================
// Authentication
// =========================

if (!getToken()) {

    window.location.replace("index.html");

}

document.getElementById("logoutBtn").onclick = logout;

let allCandidates = [];

// =========================
// Load Candidates
// =========================

async function loadCandidates() {

    try {

        const response = await fetch(

            `${API_BASE_URL}/candidates`,

            {

                headers: {

                    Authorization: `Bearer ${getToken()}`

                }

            }

        );

        if (response.status === 401) {

            logout();

            return;

        }

        allCandidates = await response.json();

        populateJobFilter();

        applyFilters();

    }

    catch (error) {

        console.error(error);

        alert("Unable to load candidates.");

    }

}

// =========================
// Populate Job Filter
// =========================

function populateJobFilter() {

    const select = document.getElementById("jobFilter");

    select.innerHTML = `<option value="">All Jobs</option>`;

    const jobs = [...new Set(allCandidates.map(c => c.job_title))];

    jobs.forEach(job => {

        const option = document.createElement("option");

        option.value = job;

        option.textContent = job;

        select.appendChild(option);

    });

}

// =========================
// Statistics
// =========================

function updateStatistics(candidates) {

    document.getElementById("totalCandidates").textContent =
        candidates.length;

    document.getElementById("excellentCount").textContent =
        candidates.filter(c => c.ats_score >= 80).length;

    document.getElementById("averageCount").textContent =
        candidates.filter(
            c => c.ats_score >= 60 && c.ats_score < 80
        ).length;

    document.getElementById("reviewCount").textContent =
        candidates.filter(c => c.ats_score < 60).length;

}

// =========================
// Render Table
// =========================

function renderTable(candidates) {

    const tbody = document.querySelector(
        "#candidateTable tbody"
    );

    tbody.innerHTML = "";

    if (candidates.length === 0) {

        tbody.innerHTML = `

<tr>

<td colspan="7" class="empty-table">

No Candidates Found

</td>

</tr>

`;

        return;

    }

    candidates.forEach(candidate => {

        let atsBadge = "badge-red";

        if (candidate.ats_score >= 80) {

            atsBadge = "badge-green";

        }

        else if (candidate.ats_score >= 60) {

            atsBadge = "badge-orange";

        }

        let recommendationClass = "recommend-review";

        const recommendation =
            candidate.recommendation.toLowerCase();

        if (recommendation.includes("hire")) {

            recommendationClass = "recommend-good";

        }

        else if (recommendation.includes("reject")) {

            recommendationClass = "recommend-reject";

        }

        tbody.innerHTML += `
                <tr>

            <td>

                <div class="rank-circle">

                    ${candidate.rank}

                </div>

            </td>

            <td>

                <div class="candidate-name">

                    ${candidate.candidate_name || "Unknown Candidate"}

                </div>

            </td>

            <td>

                <div class="candidate-email">

                    ${candidate.email || "-"}

                </div>

            </td>

            <td>

                ${candidate.job_title}

            </td>

            <td>

                <span class="${atsBadge}">

                    ${candidate.ats_score.toFixed(1)}%

                </span>

            </td>

            <td>

                <span class="${recommendationClass}">

                    ${candidate.recommendation}

                </span>

            </td>

            <td>

                <div class="action-buttons">

                    <button
                    class="btn"
                    onclick="viewCandidate(${candidate.resume_id})">

                        View

                    </button>

                    <button
                    class="btn"
                    onclick="downloadResume(${candidate.resume_id})">

                        PDF

                    </button>

                </div>

            </td>

        </tr>

        `;

    });

}

// =========================
// Apply Filters
// =========================

function applyFilters() {

    const keyword = document
        .getElementById("searchInput")
        .value
        .toLowerCase();

    const selectedJob =
        document.getElementById("jobFilter").value;

    const selectedRecommendation =
        document.getElementById("recommendationFilter").value;

    const selectedScore =
        document.getElementById("scoreFilter").value;

    const filtered = allCandidates.filter(candidate => {

        const matchSearch =

            (candidate.candidate_name || "")
            .toLowerCase()
            .includes(keyword)

            ||

            (candidate.email || "")
            .toLowerCase()
            .includes(keyword)

            ||

            (candidate.job_title || "")
            .toLowerCase()
            .includes(keyword);

        const matchJob =

            !selectedJob ||

            candidate.job_title === selectedJob;

        const matchRecommendation =

            !selectedRecommendation ||

            candidate.recommendation
            .toLowerCase()
            .includes(selectedRecommendation);

        let matchScore = true;

        if(selectedScore==="80"){

            matchScore =
                candidate.ats_score >= 80;

        }

        else if(selectedScore==="60"){

            matchScore =
                candidate.ats_score >= 60 &&
                candidate.ats_score < 80;

        }

        else if(selectedScore==="0"){

            matchScore =
                candidate.ats_score < 60;

        }

        return (

            matchSearch &&

            matchJob &&

            matchRecommendation &&

            matchScore

        );

    });

    updateStatistics(filtered);

    renderTable(filtered);

}

// =========================
// Events
// =========================

document
.getElementById("searchInput")
.addEventListener("keyup", applyFilters);

document
.getElementById("jobFilter")
.addEventListener("change", applyFilters);

document
.getElementById("recommendationFilter")
.addEventListener("change", applyFilters);

document
.getElementById("scoreFilter")
.addEventListener("change", applyFilters);

// =========================
// View Candidate
// =========================

function viewCandidate(resumeId){

    window.location.href =
        `candidate-details.html?id=${resumeId}`;

}

// =========================
// Download Resume
// =========================

function downloadResume(resumeId){

    fetch(

        `${API_BASE_URL}/candidates/${resumeId}/download`,

        {

            headers:{

                Authorization:
                `Bearer ${getToken()}`

            }

        }

    )

    .then(response=>{

        if(!response.ok){

            throw new Error();

        }

        return response.blob();

    })

    .then(blob=>{

        const url =
            window.URL.createObjectURL(blob);

        const a =
            document.createElement("a");

        a.href = url;

        a.download = "resume.pdf";

        document.body.appendChild(a);

        a.click();

        a.remove();

        window.URL.revokeObjectURL(url);

    })

    .catch(()=>{

        alert("Unable to download resume.");

    });

}

// =========================
// Start
// =========================

loadCandidates();
