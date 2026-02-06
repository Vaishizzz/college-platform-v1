let selectedUserId = null;
const messagesDiv = document.getElementById("messages");

document.querySelectorAll(".user").forEach(user => {
  user.addEventListener("click", () => {
    document.querySelectorAll(".user").forEach(u => u.classList.remove("active"));
    user.classList.add("active");

    selectedUserId = user.dataset.id;
    loadMessages();
  });
});

function loadMessages() {
  fetch(`/chat/history/${selectedUserId}`)
    .then(res => res.json())
    .then(data => {
      messagesDiv.innerHTML = "";
      data.forEach(msg => {
        const div = document.createElement("div");
        div.className = msg.sender_id == SESSION_USER_ID ? "msg sent" : "msg received";
        div.textContent = msg.message;
        messagesDiv.appendChild(div);
      });
    });
}

document.getElementById("chatForm").addEventListener("submit", e => {
  e.preventDefault();
  if (!selectedUserId) return alert("Select a user");

  fetch("/chat/send", {
    method: "POST",
    headers: {"Content-Type": "application/x-www-form-urlencoded"},
    body: `receiver_id=${selectedUserId}&message=${messageInput.value}`
  }).then(() => {
    messageInput.value = "";
    loadMessages();
  });
});
