from flask import Flask, request, jsonify, render_template
import requests
import os
from datetime import datetime

app = Flask(__name__)

AGENT_URL = "http://agent:5001/analyze"

blocked_ips = set()
logs = []

latest_result = {
    "decision": "normal",
    "attack_type": "normal"
}


@app.route("/logs", methods=["POST"])
def receive_logs():
    data = request.json
    ip = data.get("ip", "unknown")

    timestamp = datetime.now().strftime("%H:%M:%S")

    if ip in blocked_ips:
        print(f"⛔ Dropping request from blocked IP: {ip}", flush=True)
        logs.append(f"[{timestamp}] ⛔ BLOCKED {ip}")
        return jsonify({"status": "blocked"})

    print("📥 Received log:", data, flush=True)

    # 🤖 send to agent
    try:
        response = requests.post(AGENT_URL, json=data)
        result = response.json()
    except Exception as e:
        print("Agent error:", e)
        result = {
            "decision": "normal",
            "attack_type": "unknown"
        }

    print(f"🧠 Agent decision: {result}", flush=True)

    global latest_result
    latest_result = result

    action = "none"

    # 🚨 block if needed
    if result["decision"] == "alert":
        if ip not in blocked_ips:
            print(f"🚨 Blocking IP: {ip}", flush=True)
            os.system(f"iptables -A INPUT -s {ip} -j DROP")
            blocked_ips.add(ip)
            action = "blocked_ip"

    # 🧾 store log
    logs.append(f"[{timestamp}] 🚨 {result['attack_type']} → {action} → {ip}")

    # keep only last 100 logs
    if len(logs) > 100:
        logs.pop(0)

    return jsonify({
        "status": "processed",
        "decision": result["decision"]
    })


# 🔥 THIS FIXES YOUR FRONTEND
@app.route("/status")
def status():
    return jsonify({
        "logs": logs,
        "status": "UNDER ATTACK" if latest_result["decision"] == "alert" else "SAFE",
        "attack_type": latest_result["attack_type"]
    })


@app.route("/")
def home():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)