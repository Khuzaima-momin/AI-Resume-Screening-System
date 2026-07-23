async function loadDashboard() {

    const response = await fetch(

        `${API_BASE_URL}/analytics/dashboard`,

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

    const data = await response.json();

    document.getElementById(

        "totalJobs"

    ).innerHTML = data.total_jobs;

    document.getElementById(

        "totalCandidates"

    ).innerHTML = data.total_candidates;

    document.getElementById(

        "averageATS"

    ).innerHTML =

        data.average_ats_score + "%";

    document.getElementById(

        "highestATS"

    ).innerHTML =

        data.highest_ats_score + "%";

}

loadDashboard();

document.getElementById(

    "logoutBtn"

).onclick = function(){

    logout();

}