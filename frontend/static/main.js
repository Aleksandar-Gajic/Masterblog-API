// -------------------
// DOM elements
// -------------------
const apiBaseUrlInput = document.getElementById("api-base-url");
const titleInput = document.getElementById("post-title");
const contentInput = document.getElementById("post-content");
const postContainer = document.getElementById("post-container");

// -------------------
// Display posts in the page
// -------------------
function displayPosts(posts) {
    postContainer.innerHTML = ""; // Clear container
    posts.forEach(post => {
        const postDiv = document.createElement("div");
        postDiv.className = "post";
        postDiv.innerHTML = `
            <h3>${post.title}</h3>
            <p>${post.content}</p>
            <button onclick="deletePost(${post.id})">Delete</button>
        `;
        postContainer.appendChild(postDiv);
    });
}

// -------------------
// GET all posts
// -------------------
function loadPosts() {
    const baseUrl = apiBaseUrlInput.value;
    fetch(`${baseUrl}/posts`)
        .then(res => res.json())
        .then(data => displayPosts(data))
        .catch(err => console.error("Error loading posts:", err));
}

// -------------------
// POST a new post
// -------------------
function addPost() {
    const baseUrl = apiBaseUrlInput.value;
    const title = titleInput.value.trim();
    const content = contentInput.value.trim();

    if (!title || !content) {
        alert("Both title and content are required!");
        return;
    }

    fetch(`${baseUrl}/posts`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ title, content })
    })
    .then(res => {
        if (!res.ok) return res.json().then(err => { throw err; });
        return res.json();
    })
    .then(newPost => {
        loadPosts(); // refresh posts
        titleInput.value = "";
        contentInput.value = "";
    })
    .catch(err => {
        alert("Error: " + (err.error || "Unknown error"));
    });
}

// -------------------
// DELETE a post by ID
// -------------------
function deletePost(postId) {
    const baseUrl = apiBaseUrlInput.value;

    fetch(`${baseUrl}/posts/${postId}`, {
        method: "DELETE"
    })
    .then(res => {
        if (!res.ok) return res.json().then(err => { throw err; });
        return res.json();
    })
    .then(data => {
        alert(data.message); // Optional: show confirmation
        loadPosts(); // refresh posts
    })
    .catch(err => {
        alert("Error: " + (err.error || "Unknown error"));
    });
}

// -------------------
// Auto-load posts on page load
// -------------------
window.addEventListener("load", loadPosts);