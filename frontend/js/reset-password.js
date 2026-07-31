const form = document.getElementById("resetPasswordForm");

const password = document.getElementById("password");

const confirmPassword = document.getElementById("confirmPassword");

const resetBtn = document.getElementById("resetBtn");

const toast = document.getElementById("toast");

const passwordMatch = document.getElementById("passwordMatch");

const strengthBar = document.getElementById("strengthBar");

const strengthText = document.getElementById("strengthText");

const ruleLength = document.getElementById("ruleLength");

const ruleUpper = document.getElementById("ruleUpper");

const ruleLower = document.getElementById("ruleLower");

const ruleNumber = document.getElementById("ruleNumber");

const ruleSpecial = document.getElementById("ruleSpecial");


const togglePassword = document.getElementById("togglePassword");

const toggleConfirmPassword = document.getElementById("toggleConfirmPassword");


const token = new URLSearchParams(

    window.location.search

).get("token");


function showToast(message, type = "success") {

    toast.innerHTML = message;

    toast.className = `toast show ${type}`;

    setTimeout(() => {

        toast.classList.remove("show");

    }, 3500);

}


togglePassword.addEventListener("click", () => {

    password.type =

        password.type === "password"

            ? "text"

            : "password";

});


toggleConfirmPassword.addEventListener("click", () => {

    confirmPassword.type =

        confirmPassword.type === "password"

            ? "text"

            : "password";

});


password.addEventListener("input", () => {

    const value = password.value;

    let score = 0;

    const hasLength = value.length >= 8;

    const hasUpper = /[A-Z]/.test(value);

    const hasLower = /[a-z]/.test(value);

    const hasNumber = /\d/.test(value);

    const hasSpecial = /[^A-Za-z0-9]/.test(value);


    ruleLength.innerHTML =

        hasLength

            ? "✔ Minimum 8 characters"

            : "✖ Minimum 8 characters";

    ruleUpper.innerHTML =

        hasUpper

            ? "✔ One uppercase letter"

            : "✖ One uppercase letter";

    ruleLower.innerHTML =

        hasLower

            ? "✔ One lowercase letter"

            : "✖ One lowercase letter";

    ruleNumber.innerHTML =

        hasNumber

            ? "✔ One number"

            : "✖ One number";

    ruleSpecial.innerHTML =

        hasSpecial

            ? "✔ One special character"

            : "✖ One special character";


    if (hasLength) score++;

    if (hasUpper) score++;

    if (hasLower) score++;

    if (hasNumber) score++;

    if (hasSpecial) score++;


    strengthBar.style.width = `${score * 20}%`;


    if (score <= 2) {

        strengthBar.style.background = "#ef4444";

        strengthText.innerHTML = "Weak Password";

    }

    else if (score === 3 || score === 4) {

        strengthBar.style.background = "#f59e0b";

        strengthText.innerHTML = "Medium Password";

    }

    else {

        strengthBar.style.background = "#22c55e";

        strengthText.innerHTML = "Strong Password";

    }

});
confirmPassword.addEventListener("input", () => {

    if (confirmPassword.value === "") {

        passwordMatch.innerHTML = "";

        return;

    }

    if (password.value === confirmPassword.value) {

        passwordMatch.innerHTML = "✔ Passwords match";

        passwordMatch.style.color = "#22c55e";

    }

    else {

        passwordMatch.innerHTML = "✖ Passwords do not match";

        passwordMatch.style.color = "#ef4444";

    }

});


form.addEventListener("submit", async (e) => {

    e.preventDefault();

    if (!token) {

        showToast(

            "Invalid or expired reset link.",

            "error"

        );

        return;

    }

    if (password.value !== confirmPassword.value) {

        showToast(

            "Passwords do not match.",

            "error"

        );

        return;

    }

    resetBtn.disabled = true;

    resetBtn.innerHTML = "Resetting Password...";

    try {

        const response = await fetch(

            `${API_BASE_URL}/auth/reset-password`,

            {

                method: "POST",

                headers: {

                    "Content-Type": "application/json"

                },

                body: JSON.stringify({

                    token: token,

                    password: password.value

                })

            }

        );

        const data = await response.json();

        if (response.ok) {

            showToast(

                "Password changed successfully.",

                "success"

            );

            resetBtn.innerHTML =

                "Redirecting...";

            setTimeout(() => {

                window.location.href =

                    "index.html";

            }, 2000);

        }

        else {

            showToast(

                data.detail ||

                "Unable to reset password.",

                "error"

            );

            resetBtn.disabled = false;

            resetBtn.innerHTML =

                "Reset Password";

        }

    }

    catch (error) {

        showToast(

            "Network error. Please try again.",

            "error"

        );

        resetBtn.disabled = false;

        resetBtn.innerHTML =

            "Reset Password";

    }

});