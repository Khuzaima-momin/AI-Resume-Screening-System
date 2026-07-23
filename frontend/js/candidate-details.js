// ======================================================
// Candidate Details
// Part 1
// ======================================================

// --------------------
// Authentication
// --------------------

if (!getToken()) {
    window.location = "index.html";
}

document.getElementById("logoutBtn").onclick = logout;

// --------------------
// Resume ID
// --------------------

const params = new URLSearchParams(window.location.search);

const resumeId = params.get("id");

let expanded = false;

let resumeText = "";

// --------------------
// Load Candidate
// --------------------

async function loadCandidate() {

    try {

        const response = await fetch(

            `${API_BASE_URL}/candidates/${resumeId}`,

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

        if (!response.ok) {

            alert("Unable to load candidate.");

            return;

        }

        const candidate = await response.json();

        renderCandidate(candidate);

    }

    catch (error) {

        console.error(error);

        alert("Server Error.");

    }

}

// --------------------
// Render Candidate
// --------------------

function renderCandidate(candidate) {

    let scoreClass = "score-red";
    let progressClass = "progress-red";
    let badgeClass = "badge-red";

    if (candidate.ats.score >= 80) {

        scoreClass = "score-green";
        progressClass = "progress-green";
        badgeClass = "badge-green";

    }

    else if (candidate.ats.score >= 60) {

        scoreClass = "score-orange";
        progressClass = "progress-orange";
        badgeClass = "badge-orange";

    }

    document.getElementById("candidateCard").innerHTML = `

<div class="ats-card">

<div class="score-circle ${scoreClass}">
${candidate.ats.score.toFixed(1)}%
</div>

<div class="score-label">
ATS SCORE
</div>

<div class="progress">

<div
class="progress-bar ${progressClass}"
style="width:${candidate.ats.score}%">
</div>

</div>

<div class="stat-grid">

<div class="stat-card">

<div class="stat-title">
Similarity
</div>

<div class="stat-value">
${candidate.ats.similarity.toFixed(1)}%
</div>

</div>

<div class="stat-card">

<div class="stat-title">
Recommendation
</div>

<div class="badge ${badgeClass}">
${candidate.ats.recommendation}
</div>

</div>

</div>

</div>

<div class="profile-card">

<h2>
${candidate.candidate_name || "Unknown Candidate"}
</h2>

<div class="info-row">
📧 ${candidate.email || "-"}
</div>

<div class="info-row">
📱 ${candidate.phone || "-"}
</div>

<div class="info-row">
💼 ${candidate.job.title}
</div>

<hr>

<h3>Matched Skills</h3>

<div class="skill-list">

${candidate.ats.matched_skills.map(skill => `

<span class="skill-chip">
${skill}
</span>

`).join("")}

</div>

<hr>

<h3>Missing Skills</h3>

<div class="skill-list">

${candidate.ats.missing_skills.map(skill => `

<span class="skill-chip missing-chip">
${skill}
</span>

`).join("")}

</div>

<hr>

<p>

<b>Uploaded:</b>

${new Date(candidate.uploaded_at).toLocaleString()}

</p>

<p>

<b>Applied:</b>

${new Date(candidate.applied_at).toLocaleString()}

</p>

</div>

`;

    // --------------------
    // Resume Preview
    // --------------------

    resumeText = candidate.resume_text || "No Resume Found.";

    const preview = document.getElementById("resumePreview");

    if (resumeText.length > 700) {

        preview.textContent = resumeText.substring(0, 700) + "...";

    }

    else {

        preview.textContent = resumeText;

        document.getElementById("toggleResume").style.display = "none";

    }

}

// ======================================================
// Candidate Details
// Part 2
// ======================================================

// --------------------
// Read More / Read Less
// --------------------

document.getElementById("toggleResume").addEventListener("click", function () {

    const preview = document.getElementById("resumePreview");

    if (!expanded) {

    preview.textContent = resumeText;

    preview.classList.add("expanded");

    this.innerText = "Read Less";

    expanded = true;

}

   else {

    preview.classList.remove("expanded");

    if (resumeText.length > 700) {

        preview.textContent = resumeText.substring(0,700)+"...";

    }

    else {

        preview.textContent = resumeText;

    }

    this.innerText="Read More";

    expanded=false;

}

});

// --------------------
// Download Resume
// --------------------

async function downloadResume() {

    try {

        const response = await fetch(

            `${API_BASE_URL}/candidates/${resumeId}/download`,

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

        if (!response.ok) {

            alert("Unable to download resume.");

            return;

        }

        const blob = await response.blob();

        // Verify that we actually received a PDF
        if (blob.type !== "application/pdf") {

            alert("Downloaded file is not a PDF.");

            return;

        }

        const url = window.URL.createObjectURL(blob);

        const link = document.createElement("a");

        link.href = url;

        link.download = "Resume.pdf";

        document.body.appendChild(link);

        link.click();

        document.body.removeChild(link);

        window.URL.revokeObjectURL(url);

    }

    catch (error) {

        console.error(error);

        alert("Download failed.");

    }

}

// --------------------
// Download Button
// --------------------

document.getElementById("downloadResume").addEventListener(

    "click",

    downloadResume

);

// --------------------
// Start Page
// --------------------

loadCandidate();