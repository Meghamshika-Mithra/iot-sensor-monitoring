# IoT Sensor Monitoring System

An end-to-end system to collect, store, and visualise real-time sensor data.
Built with Python, FastAPI, SQLite, and a pure HTML/JS dashboard.

---

## Architecture

```
ESP32 / Simulator  →  FastAPI Backend  →  SQLite DB
                                  ↑
                          Dashboard (HTML/JS) polls every 3s
```

---

## Features

- REST API to receive and store sensor readings (POST)
- REST API to retrieve readings for the dashboard (GET)
- Real-time dashboard with live temperature & humidity charts
- Threshold alert when temperature exceeds 40 °C
- Fully containerised with Docker

---

## Project Structure

```
sensor-project/
├── sensor-backend/
│   ├── app/
│   │   ├── database.py   ← SQLite logic
│   │   ├── models.py     ← Pydantic schemas
│   │   └── routes.py     ← API endpoints
│   ├── main.py           ← FastAPI app entry point
│   ├── requirements.txt
│   └── Dockerfile
├── simulator/
│   └── esp32_simulator.py  ← Sends fake sensor data
├── tests/
│   └── test_api.py
├── iot-dashboard/
│   ├── index.html
│   └── js/app.js
├── docker-compose.yml
└── README.md
```

---

## Run Locally (without Docker)

**Terminal 1 — Start the backend:**
```bash
cd sensor-backend
pip install -r requirements.txt
uvicorn main:app --reload
```

**Terminal 2 — Start the simulator:**
```bash
python simulator/esp32_simulator.py
```

**Browser — Open the dashboard:**
```
Open  iot-dashboard/index.html  in your browser
```

**API docs (auto-generated):**
```
http://localhost:8000/docs
```

---

## Run with Docker

```bash
docker-compose up --build
```

---

## Run Tests

```bash
pytest tests/test_api.py -v
```

---

## Tech Stack

| Layer      | Technology              |
|------------|-------------------------|
| Backend    | Python, FastAPI, Uvicorn|
| Database   | SQLite (via stdlib)     |
| Validation | Pydantic                |
| Tests      | pytest, httpx           |
| Frontend   | HTML, CSS, Chart.js     |
| DevOps     | Docker, Docker Compose  |

---

## Screenshots

<img width="1851" height="908" alt="Screenshot 2026-06-04 143659" src="https://github.com/user-attachments/assets/7b16cf08-e3de-4a9e-b9a5-a258369214de" />

