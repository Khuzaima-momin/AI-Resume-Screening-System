// ======================================================
// AI Resume Screening System
// Professional Login
// ======================================================

// ==========================
// Elements
// ==========================

const loginForm = document.getElementById("loginForm");
const loginBtn = document.getElementById("loginBtn");
const email = document.getElementById("email");
const password = document.getElementById("password");
const rememberMe = document.getElementById("rememberMe");
const togglePassword = document.getElementById("togglePassword");
const toast = document.getElementById("toast");

// ==========================
// Toast
// ==========================

function showToast(message, type = "success") {

    toast.className = "toast show " + type;
    toast.innerText = message;

    setTimeout(() => {
        toast.classList.remove("show");
    }, 3000);

}

// ==========================
// Email Validation
// ==========================

function isValidEmail(value) {

    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);

}

// ==========================
// Show Password
// ==========================

if (togglePassword) {

    togglePassword.addEventListener("click", function () {

        if (password.type === "password") {

            password.type = "text";
            this.innerHTML = "🙈";

        } else {

            password.type = "password";
            this.innerHTML = "👁";

        }

    });

}

// ==========================
// Login
// ==========================

if (loginForm) {

    loginForm.addEventListener("submit", async function (e) {

        e.preventDefault();

        const emailValue = email.value.trim();
        const passwordValue = password.value;

        // ------------------
        // Validation
        // ------------------

        if (emailValue === "") {

            showToast(
                "Please enter your email address.",
                "error"
            );

            email.focus();
            return;

        }

        if (!isValidEmail(emailValue)) {

            showToast(
                "Please enter a valid email address.",
                "error"
            );

            email.focus();
            return;

        }

        if (passwordValue === "") {

            showToast(
                "Please enter your password.",
                "error"
            );

            password.focus();
            return;

        }

        // ------------------
        // Loading
        // ------------------

        loginBtn.disabled = true;
        loginBtn.innerHTML = "Signing In...";

        try {

            const response = await fetch(
                `${API_BASE_URL}/auth/login`,
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        email: emailValue,
                        password: passwordValue
                    })
                }
            );

            const data = await response.json();

            if (response.ok) {

                // Save JWT correctly
                saveToken(
                    data.access_token,
                    rememberMe && rememberMe.checked
                );

                showToast(
                    "Login Successful!",
                    "success"
                );

                loginBtn.innerHTML = "Redirecting...";

                setTimeout(() => {

                    window.location.href = "dashboard.html";

                }, 1200);

            } else {
                                showToast(
                    data.detail ||
                    "Incorrect email or password.",
                    "error"
                );

                loginBtn.disabled = false;
                loginBtn.innerHTML = "Login";

            }

        } catch (error) {

            console.error(error);

            showToast(
                "Unable to connect to server.",
                "error"
            );

            loginBtn.disabled = false;
            loginBtn.innerHTML = "Login";

        }

    });

}

// ==========================
// Auto Focus
// ==========================

window.addEventListener(
    "load",
    function () {

        if (email) {
            email.focus();
        }

    }
);

// ==========================
// Press Enter
// ==========================

document.addEventListener(
    "keydown",
    function (e) {

        if (e.key === "Enter" && loginForm) {

            loginForm.requestSubmit();

        }

    }
);