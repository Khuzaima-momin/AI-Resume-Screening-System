// ======================================================
// AI Resume Screening System
// Professional Register Page
// Part 1
// ======================================================

// ==========================
// Form Elements
// ==========================

const registerForm = document.getElementById("registerForm");
const registerBtn = document.getElementById("registerBtn");

const fullName = document.getElementById("full_name");
const email = document.getElementById("email");
const password = document.getElementById("password");
const confirmPassword = document.getElementById("confirm_password");

const togglePassword =
    document.getElementById("togglePassword");

const toggleConfirmPassword =
    document.getElementById("toggleConfirmPassword");

const strengthBar =
    document.getElementById("strengthBar");

const strengthText =
    document.getElementById("strengthText");

const passwordMatch =
    document.getElementById("passwordMatch");

const toast =
    document.getElementById("toast");

// ==========================
// Password Rules
// ==========================

const ruleLength =
    document.getElementById("ruleLength");

const ruleUpper =
    document.getElementById("ruleUpper");

const ruleLower =
    document.getElementById("ruleLower");

const ruleNumber =
    document.getElementById("ruleNumber");

const ruleSpecial =
    document.getElementById("ruleSpecial");

// ==========================
// Toast Notification
// ==========================

function showToast(message, type = "success") {

    toast.className = "toast show " + type;

    toast.innerText = message;

    setTimeout(() => {

        toast.classList.remove("show");

    }, 3000);

}

// ==========================
// Rule Helper
// ==========================

function updateRule(element, valid, text) {

    if (valid) {

        element.innerHTML = "✔ " + text;

        element.style.color = "#16a34a";

    }

    else {

        element.innerHTML = "✖ " + text;

        element.style.color = "#dc2626";

    }

}

// ==========================
// Password Strength
// ==========================

function updateStrength() {

    const value = password.value;

    let score = 0;

    const hasLength = value.length >= 8;
    const hasUpper = /[A-Z]/.test(value);
    const hasLower = /[a-z]/.test(value);
    const hasNumber = /[0-9]/.test(value);
    const hasSpecial = /[^A-Za-z0-9]/.test(value);

    updateRule(
        ruleLength,
        hasLength,
        "Minimum 8 characters"
    );

    updateRule(
        ruleUpper,
        hasUpper,
        "One uppercase letter"
    );

    updateRule(
        ruleLower,
        hasLower,
        "One lowercase letter"
    );

    updateRule(
        ruleNumber,
        hasNumber,
        "One number"
    );

    updateRule(
        ruleSpecial,
        hasSpecial,
        "One special character"
    );

    if (hasLength) score++;
    if (hasUpper) score++;
    if (hasLower) score++;
    if (hasNumber) score++;
    if (hasSpecial) score++;

    strengthBar.style.width = (score * 20) + "%";

    if (score <= 2) {

        strengthBar.style.background = "#ef4444";

        strengthText.innerText = "Weak Password";

        strengthText.style.color = "#ef4444";

    }

    else if (score <= 4) {

        strengthBar.style.background = "#f59e0b";

        strengthText.innerText = "Medium Password";

        strengthText.style.color = "#f59e0b";

    }

    else {

        strengthBar.style.background = "#16a34a";

        strengthText.innerText = "Strong Password";

        strengthText.style.color = "#16a34a";

    }

}

// ==========================
// Password Match
// ==========================

function checkPasswordMatch() {

    if (confirmPassword.value === "") {

        passwordMatch.innerHTML = "";

        return;

    }

    if (password.value === confirmPassword.value) {

        passwordMatch.innerHTML =
            "✔ Passwords match";

        passwordMatch.style.color = "#16a34a";

    }

    else {

        passwordMatch.innerHTML =
            "✖ Passwords do not match";

        passwordMatch.style.color = "#dc2626";

    }

}

// ==========================
// Show / Hide Password
// ==========================

togglePassword.addEventListener("click", function () {

    if (password.type === "password") {

        password.type = "text";

        this.innerHTML = "🙈";

    }

    else {

        password.type = "password";

        this.innerHTML = "👁";

    }

});

toggleConfirmPassword.addEventListener("click", function () {

    if (confirmPassword.type === "password") {

        confirmPassword.type = "text";

        this.innerHTML = "🙈";

    }

    else {

        confirmPassword.type = "password";

        this.innerHTML = "👁";

    }

});

// ==========================
// Live Events
// ==========================

password.addEventListener("input", function () {

    updateStrength();

    checkPasswordMatch();

});

confirmPassword.addEventListener("input", checkPasswordMatch);

// ==========================
// Email Validation
// ==========================

function isValidEmail(emailAddress) {

    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailAddress);

}
// ======================================================
// Professional Register
// Part 2
// ======================================================

// ==========================
// Register Form Submit
// ==========================

registerForm.addEventListener("submit", async function (e) {

    e.preventDefault();

    const full_name = fullName.value.trim();
    const emailAddress = email.value.trim();
    const passwordValue = password.value;
    const confirmValue = confirmPassword.value;

    // ----------------------
    // Validation
    // ----------------------

    if (full_name.length < 3) {

        showToast(
            "Please enter your full name.",
            "error"
        );

        fullName.focus();

        return;

    }

    if (!isValidEmail(emailAddress)) {

        showToast(
            "Please enter a valid email address.",
            "error"
        );

        email.focus();

        return;

    }

    if (passwordValue.length < 8) {

        showToast(
            "Password must contain at least 8 characters.",
            "error"
        );

        password.focus();

        return;

    }

    if (!/[A-Z]/.test(passwordValue)) {

        showToast(
            "Password must contain one uppercase letter.",
            "error"
        );

        password.focus();

        return;

    }

    if (!/[a-z]/.test(passwordValue)) {

        showToast(
            "Password must contain one lowercase letter.",
            "error"
        );

        password.focus();

        return;

    }

    if (!/[0-9]/.test(passwordValue)) {

        showToast(
            "Password must contain one number.",
            "error"
        );

        password.focus();

        return;

    }

    if (!/[^A-Za-z0-9]/.test(passwordValue)) {

        showToast(
            "Password must contain one special character.",
            "error"
        );

        password.focus();

        return;

    }

    if (passwordValue !== confirmValue) {

        showToast(
            "Passwords do not match.",
            "error"
        );

        confirmPassword.focus();

        return;

    }

    // ----------------------
    // Loading State
    // ----------------------

    registerBtn.disabled = true;

    registerBtn.innerHTML = "Creating Account...";

    try {

        const response = await fetch(
    "http://127.0.0.1:8000/api/v1/auth/register",

            {

                method: "POST",

                headers: {

                    "Content-Type": "application/json"

                },

                body: JSON.stringify({

                    full_name: full_name,

                    email: emailAddress,

                    password: passwordValue

                })

            }

        );

        const data = await response.json();

        if (response.ok) {

            showToast(

                "Account created successfully!",

                "success"

            );

            registerBtn.innerHTML =

                "Redirecting...";

            setTimeout(() => {

                window.location.href =

                    "index.html";

            }, 1800);

        }

        else {

            showToast(

                data.detail ||

                "Registration failed.",

                "error"

            );

            registerBtn.disabled = false;

            registerBtn.innerHTML =

                "Create Account";

        }

    }

    catch (error) {

        console.error(error);

        showToast(

            "Unable to connect to the server.",

            "error"

        );

        registerBtn.disabled = false;

        registerBtn.innerHTML =

            "Create Account";

    }

});

// ======================================================
// Auto Focus
// ======================================================

window.addEventListener("load", function () {

    fullName.focus();

});

// ======================================================
// Press Enter Support
// ======================================================

document.addEventListener("keydown", function (e) {

    if (e.key === "Enter") {

        if (

            document.activeElement.tagName !==

            "BUTTON"

        ) {

            registerForm.requestSubmit();

        }

    }

});