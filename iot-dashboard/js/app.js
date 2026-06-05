// ── Config ────────────────────────────────────────────────────────────────────
const API           = "http://localhost:8000";
const POLL_MS       = 3000;   // fetch new data every 3 seconds
const TEMP_ALERT    = 40;     // °C — alert threshold
const MAX_POINTS    = 15;     // how many points to show on the chart

// ── Chart setup ───────────────────────────────────────────────────────────────
const ctx = document.getElementById("chart").getContext("2d");

const chart = new Chart(ctx, {
  type: "line",
  data: {
    labels: [],
    datasets: [
      {
        label: "Temperature (°C)",
        data: [],
        borderColor: "#ff3b5c",
        backgroundColor: "rgba(255,59,92,0.08)",
        borderWidth: 2,
        pointRadius: 4,
        pointBackgroundColor: "#ff3b5c",
        tension: 0.4,
        fill: true,
      },
      {
        label: "Humidity (%)",
        data: [],
        borderColor: "#00e5ff",
        backgroundColor: "rgba(0,229,255,0.08)",
        borderWidth: 2,
        pointRadius: 4,
        pointBackgroundColor: "#00e5ff",
        tension: 0.4,
        fill: true,
      },
    ],
  },
  options: {
    responsive: true,
    animation: { duration: 400 },
    plugins: {
      legend: {
        labels: {
          color: "#cdd6f4",
          font: { family: "'Share Tech Mono', monospace", size: 12 },
        },
      },
    },
    scales: {
      x: {
        ticks: { color: "#6c7a9c", font: { family: "monospace", size: 11 } },
        grid:  { color: "#1e2d50" },
      },
      y: {
        ticks: { color: "#6c7a9c", font: { family: "monospace", size: 11 } },
        grid:  { color: "#1e2d50" },
      },
    },
  },
});

// ── Main update function ──────────────────────────────────────────────────────
async function update() {
  try {
    const res  = await fetch(`${API}/sensors/data`);
    const json = await res.json();

    // Reverse so oldest is on the left of the chart
    const readings = json.data.slice(0, MAX_POINTS).reverse();

    if (readings.length === 0) {
      document.getElementById("statusText").textContent = "No data yet";
      return;
    }

    const latest = readings[readings.length - 1];

    // ── Update stat cards ───────────────────────────────────────────────────
    document.getElementById("cardSensor").textContent   = latest.sensor_id;
    document.getElementById("cardTemp").textContent     = `${latest.temperature}°`;
    document.getElementById("cardHumidity").textContent = `${latest.humidity}%`;
    document.getElementById("cardCount").textContent    = json.count;

    // ── Alert if temperature is too high ────────────────────────────────────
    const alertBox = document.getElementById("alertBox");
    alertBox.style.display =
      latest.temperature > TEMP_ALERT ? "block" : "none";

    // ── Update chart ────────────────────────────────────────────────────────
    // Show only the time part of the ISO timestamp (HH:MM:SS)
    chart.data.labels                  = readings.map(r => r.timestamp.slice(11, 19));
    chart.data.datasets[0].data        = readings.map(r => r.temperature);
    chart.data.datasets[1].data        = readings.map(r => r.humidity);
    chart.update();

    // ── Status bar ──────────────────────────────────────────────────────────
    document.getElementById("statusText").textContent  = "Live";
    document.getElementById("lastUpdated").textContent =
      `Last updated: ${new Date().toLocaleTimeString()}`;

  } catch (err) {
    // If the API is down, show an error but don't crash
    document.getElementById("statusText").textContent  = "API unreachable";
    document.getElementById("lastUpdated").textContent =
      `⚠ Cannot reach ${API} — is the backend running?`;
    console.error("Fetch error:", err);
  }
}

// ── Run immediately, then repeat every POLL_MS ────────────────────────────────
update();
setInterval(update, POLL_MS);
