from flask import Flask, request, jsonify
from model import predict
from collections import defaultdict
import time

app = Flask(__name__)

# Track failed logins (brute force)
attempts = defaultdict(list)

# Track ALL requests (DDoS)
request_logs = defaultdict(list)


@app.route("/")
def home():
    return "Agent running 🤖"


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    ip = data.get("ip", "unknown")
    now = time.time()

    print("Received log:", data, flush=True)

    # ---------------- TRACK ALL REQUESTS (DDoS) ---------------- #
    request_logs[ip].append(now)
    request_logs[ip] = [t for t in request_logs[ip] if now - t < 10]

    # ---------------- TRACK FAILED LOGINS (BRUTE FORCE) ---------------- #
    if data.get("action") == "failed_login":
        attempts[ip].append(now)

    attempts[ip] = [t for t in attempts[ip] if now - t < 10]

    # ---------------- FEATURES ---------------- #
    failed_attempts = len(attempts[ip])
    total_requests = len(request_logs[ip])
    request_rate = total_requests / 10  # requests per second

    features = [failed_attempts, request_rate]

    # ---------------- ML PREDICTION ---------------- #
    prediction = predict(features)

    print(f"ML Features: {features}", flush=True)
    print(f"ML Prediction: {prediction}", flush=True)

    # ---------------- DECISION ---------------- #
    decision = "alert" if prediction == 1 else "normal"

    # ---------------- ATTACK TYPE CLASSIFICATION ---------------- #
    if failed_attempts > 5:
        attack_type = "brute_force"
    elif request_rate > 5:
        attack_type = "ddos"
    else:
        attack_type = "normal"

    print(f"Attack Type: {attack_type}", flush=True)

    return jsonify({
        "decision": decision,
        "attack_type": attack_type,
        "features": {
            "failed_attempts": failed_attempts,
            "request_rate": request_rate
        }
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)