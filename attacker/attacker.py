import requests
import time
import random
import threading

TARGET = "http://victim:5004/login"

# simulate multiple attackers
ATTACKER_IPS = [
    "185.199.110.153",
    "192.168.1.200",
    "10.0.0.99",
    "172.16.0.45"
]


def attack(ip):
    while True:
        payload = {
            "username": "admin",
            "password": "wrong_password",
            "ip": ip
        }

        print(f"🚨 Attacker {ip} sending request")

        try:
            requests.post(TARGET, json=payload, timeout=1)
        except:
            pass

        time.sleep(random.uniform(0.5, 1.5))


# start threads (each = attacker)
for ip in ATTACKER_IPS:
    threading.Thread(target=attack, args=(ip,)).start()


# keep main thread alive forever
while True:
    time.sleep(1)