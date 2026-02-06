fetch("/admin/logs/")
  .then(res => res.json())
  .then(data => {
    const ul = document.getElementById("logs");
    data.forEach(log => {
      const li = document.createElement("li");
      li.innerText = `${log.user_id} - ${log.action}`;
      ul.appendChild(li);
    });
  });
