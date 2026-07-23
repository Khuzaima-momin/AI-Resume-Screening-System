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

        console.log(error);

        alert("Unable to load candidates.");

    }

}

// =========================
// Populate Job Filter
// =========================

function populateJobFilter() {

    const select = document.getElementById("jobFilter");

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

function updateStatistics(candidates){

    document.getElementById("totalCandidates").innerText =
        candidates.length;

    document.getElementById("excellentCount").innerText =
        candidates.filter(c=>c.ats_score>=80).length;

    document.getElementById("averageCount").innerText =
        candidates.filter(c=>c.ats_score>=60 && c.ats_score<80).length;

    document.getElementById("reviewCount").innerText =
        candidates.filter(c=>c.ats_score<60).length;

}

// =========================
// Render Table
// =========================

function renderTable(candidates){

    const tbody =
        document.querySelector("#candidateTable tbody");

    tbody.innerHTML = "";

    if(candidates.length===0){

        tbody.innerHTML=`

        <tr>

            <td colspan="7" style="text-align:center">

                No Candidates Found

            </td>

        </tr>

        `;

        return;

    }

    candidates.forEach(candidate=>{

        let atsBadge="badge-red";

        if(candidate.ats_score>=80){

            atsBadge="badge-green";

        }

        else if(candidate.ats_score>=60){

            atsBadge="badge-orange";

        }

        let recommendation="recommend-review";

        const text =
            candidate.recommendation.toLowerCase();

        if(text.includes("hire")){

            recommendation="recommend-good";

        }

        else if(text.includes("reject")){

            recommendation="recommend-reject";

        }

        tbody.innerHTML += `

<tr>

<td>${candidate.rank}</td>

<td>${candidate.candidate_name || "-"}</td>

<td>${candidate.email || "-"}</td>

<td>${candidate.job_title}</td>

<td>

<span class="${atsBadge}">

${candidate.ats_score.toFixed(1)}%

</span>

</td>

<td>

<span class="${recommendation}">

${candidate.recommendation}

</span>

</td>

<td>

<button
class="btn"
onclick="viewCandidate(${candidate.resume_id})">

View

</button>

<button
class="btn"
style="margin-left:8px"
onclick="downloadResume(${candidate.resume_id})">

PDF

</button>

</td>

</tr>

`;

    });

}

// =========================
// Apply Filters
// =========================

function applyFilters(){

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

    let filtered = allCandidates.filter(candidate=>{

        let matchSearch =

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

        let matchJob =
            !selectedJob ||
            candidate.job_title === selectedJob;

        let matchRecommendation =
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
.addEventListener("keyup",applyFilters);

document
.getElementById("jobFilter")
.addEventListener("change",applyFilters);

document
.getElementById("recommendationFilter")
.addEventListener("change",applyFilters);

document
.getElementById("scoreFilter")
.addEventListener("change",applyFilters);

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

    window.location.href =
        `candidate-details.html?id=${resumeId}`;

}

// =========================
// Start
// =========================

loadCandidates();