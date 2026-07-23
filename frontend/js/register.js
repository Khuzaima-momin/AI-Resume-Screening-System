const registerForm = document.getElementById(
    "registerForm"
);

if (registerForm) {

    registerForm.addEventListener(
        "submit",
        async function (e) {

            e.preventDefault();

            const full_name = document.getElementById(
                "full_name"
            ).value.trim();

            const email = document.getElementById(
                "email"
            ).value.trim();

            const password = document.getElementById(
                "password"
            ).value;

            const confirm_password = document.getElementById(
                "confirm_password"
            ).value;

            if (password !== confirm_password) {

                alert("Passwords do not match.");

                return;

            }

            const response = await fetch(

                `${API_BASE_URL}/auth/register`,

                {

                    method: "POST",

                    headers: {

                        "Content-Type": "application/json"

                    },

                    body: JSON.stringify({

                        full_name,

                        email,

                        password

                    })

                }

            );

            const data = await response.json();

            if (response.ok) {

                alert(
                    "Registration successful.\nPlease login."
                );

                window.location.href = "index.html";

            }

            else {

                alert(

                    data.detail ||

                    "Registration failed."

                );

            }

        }

    );

}