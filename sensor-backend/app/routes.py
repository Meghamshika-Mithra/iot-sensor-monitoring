from fastapi import APIRouter, HTTPException
from app.models import SensorReading
from app import database

router = APIRouter()


@router.get("/health")
def health_check():
    """Quick check to confirm the API is alive."""
    return {"status": "ok", "message": "Sensor API is running"}


@router.post("/sensors/data")
def receive_reading(reading: SensorReading):
    """
    Receive a sensor reading from an ESP32 device or simulator.
    Saves it to the database and returns a confirmation.
    """
    try:
        database.insert_reading(
            reading.sensor_id,
            reading.temperature,
            reading.humidity,
        )
        return {
            "status": "saved",
            "sensor_id": reading.sensor_id,
            "temperature": reading.temperature,
            "humidity": reading.humidity,
        }
    except Exception as e:
        # Return HTTP 500 with the error message so we can debug easily
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/sensors/data")
def get_readings():
    """
    Return the 50 most recent sensor readings.
    The dashboard calls this endpoint every few seconds.
    """
    rows = database.get_all_readings()

    # Convert raw database tuples into readable dictionaries
    readings = [
        {
            "id":          row[0],
            "sensor_id":   row[1],
            "temperature": row[2],
            "humidity":    row[3],
            "timestamp":   row[4],
        }
        for row in rows
    ]

    return {"count": len(readings), "data": readings}
