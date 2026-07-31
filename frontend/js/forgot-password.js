const forgotForm = document.getElementById("forgotPasswordForm");
const emailInput = document.getElementById("email");
const forgotBtn = document.getElementById("forgotBtn");
const toast = document.getElementById("toast");


function showToast(message, type = "success") {

    toast.textContent = message;

    toast.className = `toast show ${type}`;

    setTimeout(() => {

        toast.classList.remove("show");

    }, 3500);

}


function validateEmail(email) {

    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);

}


if (forgotForm) {

    forgotForm.addEventListener(
        "submit",
        async function (e) {

            e.preventDefault();

            const email = emailInput.value.trim();

            if (!email) {

                showToast(
                    "Please enter your email address.",
                    "error"
                );

                emailInput.focus();

                return;

            }

            if (!validateEmail(email)) {

                showToast(
                    "Please enter a valid email address.",
                    "error"
                );

                emailInput.focus();

                return;

            }

            forgotBtn.disabled = true;

            forgotBtn.innerHTML = "Sending Reset Link...";

            try {

                const response = await fetch(

                    `${API_BASE_URL}/auth/forgot-password`,

                    {

                        method: "POST",

                        headers: {

                            "Content-Type": "application/json"

                        },

                        body: JSON.stringify({

                            email

                        })

                    }

                );

                const data = await response.json();

                if (response.ok) {

                    showToast(

                        "If an account exists, a password reset link has been sent."

                    );

                    forgotForm.reset();

                }

                else {

                    showToast(

                        data.detail ||

                        "Unable to process your request.",

                        "error"

                    );

                }

            }

            catch (error) {

                console.error(error);

                showToast(

                    "Unable to connect to the server.",

                    "error"

                );

            }

            finally {

                forgotBtn.disabled = false;

                forgotBtn.innerHTML = "Send Reset Link";

            }

        }

    );

}