// Backend URL

const API_BASE_URL = "http://127.0.0.1:8000/api/v1";


// Save JWT

function saveToken(token) {

    localStorage.setItem(
        "access_token",
        token
    );

}


// Get JWT

function getToken() {

    return localStorage.getItem(
        "access_token"
    );

}


// Remove JWT

function logout() {

    localStorage.removeItem(
        "access_token"
    );

    window.location.href = "index.html";

}


// Common Headers

function getHeaders() {

    return {

        "Content-Type": "application/json",

        "Authorization": `Bearer ${getToken()}`

    };

}