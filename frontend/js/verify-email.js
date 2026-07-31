const API_BASE = "http://127.0.0.1:8000/api/v1";

const statusIcon = document.getElementById("statusIcon");
const statusTitle = document.getElementById("statusTitle");
const statusText = document.getElementById("statusText");
const loginButton = document.getElementById("loginButton");

async function verifyEmail() {

    const params = new URLSearchParams(window.location.search);

    const token = params.get("token");

    if (!token) {

        statusIcon.innerHTML = "❌";

        statusTitle.innerText = "Invalid Verification Link";

        statusText.innerText =
            "The verification link is missing or invalid.";

        return;
    }

    try {

        const response = await fetch(
            `${API_BASE}/auth/verify-email?token=${token}`,
            {
                method: "GET",
            }
        );

        const data = await response.json();

        if (!response.ok) {

            throw new Error(data.detail);

        }

        statusIcon.innerHTML = "✅";

        statusTitle.innerText = "Email Verified";

        statusText.innerText =
            "Your account has been verified successfully.";

        loginButton.style.display = "inline-flex";

    }

    catch (error) {

        statusIcon.innerHTML = "❌";

        statusTitle.innerText = "Verification Failed";

        statusText.innerText = error.message;

    }

}

verifyEmail();