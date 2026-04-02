from flask import Flask, request, jsonify
import requests
import random

fake_ips = ["192.168.1.10", "10.0.0.5", "172.16.0.2"]

app = Flask(__name__)

BACKEND_URL = "http://backend:5000/logs"

@app.route("/")
def home():
    return "Victim system running 🖥️"

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    # 🔥 fake auth logic FIRST
    if password == "admin123":
        result = "login_success"
    else:
        result = "failed_login"

    # assign IP
    ip = data.get("ip", "unknown")

    # create log (ONLY ONCE)
    log = {
        "username": username,
        "action": result,
        "ip": ip
    }

    print("Sending log to backend:", log)

    # send log to backend
    requests.post(BACKEND_URL, json=log)

    return jsonify({
        "status": result
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5004)