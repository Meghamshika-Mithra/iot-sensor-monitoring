"""
ESP32 Simulator
---------------
Since we don't have a physical ESP32 right now, this script pretends
to be one. It sends fake temperature and humidity readings to our
FastAPI backend every 2 seconds.

Run this in a SEPARATE terminal while the backend is running.
"""

import requests
import random
import time

API_URL = "http://localhost:8000/sensors/data"

# Simulate 3 different sensors
SENSORS = ["sensor_01", "sensor_02", "sensor_03"]

print("=" * 50)
print("  ESP32 Simulator Started")
print("  Sending data to:", API_URL)
print("  Press Ctrl+C to stop")
print("=" * 50)

while True:
    # Generate a random reading
    payload = {
        "sensor_id":   random.choice(SENSORS),
        "temperature": round(random.uniform(20.0, 50.0), 2),  # 20°C – 50°C
        "humidity":    round(random.uniform(30.0, 90.0), 2),  # 30% – 90%
    }

    try:
        response = requests.post(API_URL, json=payload, timeout=3)

        if response.status_code == 200:
            print(f"✅ Sent   → {payload}")
        else:
            print(f"❌ Error  → Status {response.status_code}: {response.text}")

    except requests.exceptions.ConnectionError:
        print("⚠️  Cannot reach API. Is the backend running? (uvicorn main:app --reload)")

    time.sleep(2)   # wait 2 seconds before next reading
