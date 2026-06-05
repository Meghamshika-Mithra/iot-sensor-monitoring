import sqlite3
from datetime import datetime

DB_PATH = "sensors.db"


def init_db():
    """Create the database and table if they don't exist."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS readings (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            sensor_id TEXT    NOT NULL,
            temperature REAL,
            humidity    REAL,
            timestamp   TEXT
        )
    """)
    conn.commit()
    conn.close()
    print("✅ Database initialised")


def insert_reading(sensor_id: str, temperature: float, humidity: float):
    """Save one sensor reading to the database."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO readings (sensor_id, temperature, humidity, timestamp)
        VALUES (?, ?, ?, ?)
        """,
        (sensor_id, temperature, humidity, datetime.now().isoformat()),
    )
    conn.commit()
    conn.close()


def get_all_readings():
    """Return the 50 most recent readings, newest first."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM readings ORDER BY timestamp DESC LIMIT 50"
    )
    rows = cursor.fetchall()
    conn.close()
    return rows
