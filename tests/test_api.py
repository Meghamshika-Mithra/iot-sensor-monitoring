"""
API Tests
---------
These 4 tests verify that all endpoints work correctly.
Run with:  pytest tests/test_api.py -v
"""

import sys
import os

# Make sure Python can find the sensor-backend folder
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "sensor-backend"))

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


# ── Test 1: Health check ──────────────────────────────────────────────────────
def test_health_check():
    """API should respond to /health with status ok."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    print("✅ Health check passed")


# ── Test 2: Save a reading ────────────────────────────────────────────────────
def test_post_reading():
    """Posting valid sensor data should return status saved."""
    payload = {
        "sensor_id":   "test_sensor",
        "temperature": 28.5,
        "humidity":    55.0,
    }
    response = client.post("/sensors/data", json=payload)
    assert response.status_code == 200
    assert response.json()["status"] == "saved"
    assert response.json()["sensor_id"] == "test_sensor"
    print("✅ POST reading passed")


# ── Test 3: Retrieve readings ─────────────────────────────────────────────────
def test_get_readings():
    """GET /sensors/data should return a list of readings."""
    response = client.get("/sensors/data")
    assert response.status_code == 200
    body = response.json()
    assert "data" in body
    assert "count" in body
    assert isinstance(body["data"], list)
    print("✅ GET readings passed")


# ── Test 4: Invalid data rejected ────────────────────────────────────────────
def test_post_invalid_data():
    """Posting missing fields should return HTTP 422 (validation error)."""
    bad_payload = {"sensor_id": "test_sensor"}   # missing temperature and humidity
    response = client.post("/sensors/data", json=bad_payload)
    assert response.status_code == 422
    print("✅ Invalid data rejection passed")
