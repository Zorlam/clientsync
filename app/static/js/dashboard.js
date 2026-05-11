document.addEventListener("DOMContentLoaded", () => {
  loadStats();
  // Auto-refresh stats every 30 seconds to catch scheduled syncs
  setInterval(loadStats, 30000);
});

function loadStats() {
  fetch("/api/stats")
    .then(res => res.json())
    .then(data => {
      document.getElementById("stat-total").textContent    = data.total_customers;
      document.getElementById("stat-active").textContent   = data.active_customers;
      document.getElementById("stat-inactive").textContent = data.inactive_customers;
      document.getElementById("stat-pending").textContent  = data.pending_customers;
      document.getElementById("stat-syncs").textContent    = data.total_syncs;
      document.getElementById("stat-success").textContent  = data.successful_syncs;

      if (data.last_sync) {
        const date = new Date(data.last_sync);
        document.getElementById("last-sync-label").textContent =
          "Last sync: " + date.toLocaleString();
      } else {
        document.getElementById("last-sync-label").textContent = "Never synced";
      }
    })
    .catch(() => {
      document.getElementById("last-sync-label").textContent = "Could not load stats";
    });
}

function triggerSync() {
  const btn = document.getElementById("sync-btn");
  btn.disabled = true;
  btn.textContent = "Syncing...";

  fetch("/api/sync/trigger", { method: "POST" })
    .then(res => res.json())
    .then(data => {
      if (data.status === "success") {
        showToast(
          `Sync complete — ${data.records_created} created, ${data.records_updated} updated.`,
          "success"
        );
      } else {
        showToast("Sync failed: " + (data.error_message || "Unknown error"), "error");
      }
      loadStats();
    })
    .catch(() => {
      showToast("Network error — sync could not be triggered.", "error");
    })
    .finally(() => {
      btn.disabled = false;
      btn.textContent = "Sync Now";
    });
}

function showToast(message, type) {
  const toast = document.getElementById("toast");
  toast.textContent = message;
  toast.className = `toast ${type}`;
  setTimeout(() => { toast.className = "toast hidden"; }, 4000);
}