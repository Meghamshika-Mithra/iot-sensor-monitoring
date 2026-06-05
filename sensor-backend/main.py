from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes import router
from app.database import init_db

# ── App setup ────────────────────────────────────────────────────────────────
app = FastAPI(
    title="IoT Sensor Backend API",
    description="Receives and stores sensor readings from ESP32 devices.",
    version="1.0.0",
)

# ── CORS ─────────────────────────────────────────────────────────────────────
# This allows the dashboard (HTML file opened in a browser) to call the API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # In production, replace * with your frontend URL
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Database ─────────────────────────────────────────────────────────────────
# Create the SQLite database and table when the app first starts
init_db()

# ── Routes ───────────────────────────────────────────────────────────────────
app.include_router(router)
