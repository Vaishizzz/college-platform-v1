document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("marketplace-form");
  const itemsContainer = document.getElementById("items-container");
  const username = document.getElementById("current-username")?.textContent || "You";

  // ---------------- Submit new item via AJAX ----------------
  form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const formData = new FormData(form); // includes file automatically

    try {
      const response = await fetch("/marketplace/add", {
        method: "POST",
        body: formData
      });

      if (response.ok || response.redirected) {
        form.reset(); // clear the form
        fetchItems(); // refresh items after adding
      }
    } catch (err) {
      console.error("Error adding item:", err);
      alert("Failed to add item. Try again.");
    }
  });

  // ---------------- Fetch all items ----------------
  async function fetchItems() {
    try {
      const response = await fetch("/marketplace/items"); // endpoint returning JSON
      if (response.ok) {
        const data = await response.json();
        const items = data.items;

        itemsContainer.innerHTML = ""; // clear container

        if (!items.length) {
          itemsContainer.innerHTML = `<p id="no-items">No items yet. Add something!</p>`;
          return;
        }

        items.forEach(item => {
          const itemDiv = document.createElement("div");
          itemDiv.className = "item";

          // File display
          let fileHTML = "";
          if (item.file) {
            const ext = item.file.split(".").pop().toLowerCase();
            if (ext === "pdf") {
              fileHTML = `<a href="/static/uploads/marketplace/${item.file}" target="_blank">View PDF</a>`;
            } else {
              fileHTML = `<img src="/static/uploads/marketplace/${item.file}" style="max-width:200px;">`;
            }
          }

          itemDiv.innerHTML = `
            <strong>${item.title}</strong>
            <p>Price: ${item.price || "N/A"}</p>
            ${fileHTML}
            <small>Added by ${item.username} on ${item.created_at}</small>
          `;

          itemsContainer.appendChild(itemDiv);
        });
      }
    } catch (err) {
      console.error("Error fetching items:", err);
    }
  }

  // Initial fetch
  fetchItems();
  // Refresh every 5 seconds
  setInterval(fetchItems, 5000);
});
