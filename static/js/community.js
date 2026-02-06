document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("community-form");
  const textarea = document.getElementById("content");
  const postsContainer = document.getElementById("posts-container");

  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const content = textarea.value.trim();
    if (!content) return;

    const res = await fetch("/community/post", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: `content=${encodeURIComponent(content)}`
    });

    if (!res.ok) {
      alert("Post failed");
      return;
    }

    const post = await res.json();

    const div = document.createElement("div");
    div.className = "post";
    div.innerHTML = `
      <strong>${post.username}</strong>
      <p>${post.content}</p>
      <small>${post.created_at}</small>
    `;

    postsContainer.prepend(div);
    textarea.value = "";
  });
});
