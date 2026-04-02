async function startAttack() {
  const duration = document.getElementById("duration").value;

  await fetch("/start-attack", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      type: "brute",
      duration: duration
    })
  });
}

async function fetchStatus() {
  const res = await fetch("/status");
  const data = await res.json();

    const statusEl = document.getElementById("status");

    if (data.status === "UNDER ATTACK") {
      statusEl.innerText = "🔴 UNDER ATTACK";
      statusEl.className = "danger";
    } else {
      statusEl.innerText = "🟢 NORMAL";
      statusEl.className = "safe";
    }

  // ✅ REAL logs from backend
  const logBox = document.getElementById("logs");

  logBox.innerHTML = ""; // clear old logs

  data.logs.forEach(log => {
    const p = document.createElement("p");

    // 🔥 color coding
    if (log.includes("blocked_ip")) {
      p.style.color = "red";
    } else if (log.includes("brute_force")) {
      p.style.color = "orange";
    }

    p.innerText = log;
    logBox.appendChild(p);
  });

  logBox.scrollTop = logBox.scrollHeight;
}

setInterval(fetchStatus, 1000);