// ======================================================
// AI Resume Screening System
// Professional API Configuration
// ======================================================

// ==========================
// Backend URL
// ==========================

const API_BASE_URL = "http://127.0.0.1:8000/api/v1";


// ======================================================
// Save JWT Token
// ======================================================

function saveToken(token, remember = false) {

    if (remember) {

        localStorage.setItem(
            "access_token",
            token
        );

        sessionStorage.removeItem(
            "access_token"
        );

    }

    else {

        sessionStorage.setItem(
            "access_token",
            token
        );

        localStorage.removeItem(
            "access_token"
        );

    }

}


// ======================================================
// Get JWT Token
// ======================================================

function getToken() {

    return (

        localStorage.getItem("access_token") ||

        sessionStorage.getItem("access_token")

    );

}


// ======================================================
// Check Authentication
// ======================================================

function isAuthenticated() {

    return getToken() !== null;

}


// ======================================================
// Logout
// ======================================================

function logout() {

    localStorage.removeItem("access_token");

    sessionStorage.removeItem("access_token");

    window.location.replace("index.html");

}


// ======================================================
// Authorization Headers
// ======================================================

function getHeaders() {

    return {

        "Content-Type": "application/json",

        "Authorization": `Bearer ${getToken()}`

    };

}


// ======================================================
// Protect Private Pages
// ======================================================

function requireAuth() {

    if (!isAuthenticated()) {

        window.location.replace("index.html");

    }

}


// ======================================================
// Redirect Logged In Users
// ======================================================

function redirectIfLoggedIn() {

    if (isAuthenticated()) {

        window.location.replace("dashboard.html");

    }

}


// ======================================================
// Session Expired
// ======================================================

function handleUnauthorized(response) {

    if (response.status === 401) {

        logout();

        return true;

    }

    return false;

}